import re
exec(open('scratch/ink.py').read().split("s=open('out/decor.svg')")[0])
from shapely.geometry import Point
from shapely.ops import substring
line=[(656,1160),(656,1133),(650,1120),(635,1116),(608,1117),(597,1121),(592,1132),(592,1164),(599,1177),(610,1179),(636,1179)]
room=Polygon(line+[(625,1140)]).buffer(1.5).difference(ink)
g=max(getattr(room,'geoms',[room]),key=lambda a:a.area).buffer(.4)
r=LineString(g.exterior.coords)
# walk the contour from the south-east gap: keep the points that face the wall
c=list(g.exterior.coords)[:-1]
cen=Point(625,1148)
import math
ang=lambda p:math.atan2(p[1]-1148,p[0]-625)
wall=LineString(line)
k=[p for p in c if wall.distance(Point(p))<2.6 and (p[1]<1160 or p[0]<636)]
# counterclockwise on screen: from the east side over the north to the south
key=lambda p:(-ang(p)+math.radians(30))%(2*math.pi)
k.sort(key=key)
l=LineString(k).simplify(.25)
q=[(round(x,1),round(y,1)) for x,y in l.coords]
q[0]=(q[0][0],1160.0); q[-1]=(636.0,q[-1][1])
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
new=' L'.join(f(x)+','+f(y) for x,y in q)
p='out/decor.svg';s=open(p).read()
s,n=re.subn(r'(id="arena-roots" [^>]*? d=")M.*? L632,1171 ',lambda m:m[1]+'M'+new+' L632,1171 ',s);assert n==1
open(p,'w').write(s);print(len(q),new)

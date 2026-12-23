import re
from shapely.geometry import *
from shapely.ops import unary_union
D=open('drawing.svg').read();O=open('out/decor.svg').read()
pts=lambda d:[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',d)]
W=unary_union([LineString(pts(m[1])) for m in re.findall(r'id="(wall[^"]*)"[^>]* d="([^"]*)"',D)])
fl=re.search(r'id="floor-1"[^>]* d="([^"]*)"',D)[1]
F=[Polygon(pts(s)) for s in fl.split('Z') if pts(s)];F=F[0].difference(unary_union(F[1:]))
for n in('north','south'):
    d=re.search(r'id="water.sea-%s"[^>]* d="([^"]*)"'%n,O)[1];p=pts(d.split('Z')[0]);P=Polygon(p)
    print(n,P.is_valid,[(q,round(W.distance(Point(q)),1)) for q in p if W.distance(Point(q))>1.5])
    x=P.intersection(F);print('sea on floor',round(x.area,1),[tuple(map(round,g.bounds)) for g in getattr(x,'geoms',[x]) if g.area>2])
for i in('wall-t6d981','wall-t37dae','wall-t36034','wall-11','wall-t3a1de','wall-td16a7'):print(i,re.search(r'id="%s"[^>]* d="([^"]*)"'%i,D)[1])

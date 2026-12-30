# rounds the pond: a curve through the points of the hole in floor-1; the fill reaches 2 px under the floor
import re
from shapely.geometry import Polygon, LineString
P=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',"M813,1186 L816,1184 L822,1181 L823,1174 L819,1162 L810,1159 L801,1161 L790,1169 L786,1178 L787,1184 L808,1191 L802,1203 L804,1210 L809,1211 L815,1210 L819,1203 L817,1194")]
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
def curve(P):
    n=len(P); s='M%s,%s'%tuple(map(f,P[0])); pts=[]
    for i in range(n):
        a,b,c,d=P[i-1],P[i],P[(i+1)%n],P[(i+2)%n]
        # tangent lengths follow the shorter neighbour, so that no bend overshoots
        import math
        def tan(p,q,r,L):
            t=(r[0]-p[0],r[1]-p[1]); m=math.hypot(*t) or 1
            return (t[0]/m*L/3,t[1]/m*L/3)
        L=math.dist(b,c); k=lambda p:.45 if p==(808,1191) else 1
        t1=tan(a,b,c,L*k(b)); t2=tan(b,c,d,L*k(c))
        c1=(b[0]+t1[0],b[1]+t1[1]); c2=(c[0]-t2[0],c[1]-t2[1])
        s+=' C'+' '.join(f(v[0])+','+f(v[1]) for v in (c1,c2,c))
        for k in range(20):
            t=k/20;u=1-t
            pts.append(tuple(u**3*b[j]+3*u*u*t*c1[j]+3*u*t*t*c2[j]+t**3*c[j] for j in (0,1)))
    return s+' Z',pts
hole=Polygon(P)
edge,ep=curve(P); E=Polygon(ep)
# fill: hole and edge, 2 px wider, straight pieces: its rim lies under the floor
F=hole.union(E.buffer(0)).buffer(2,quad_segs=2).simplify(.4)
fill='M'+' L'.join(f(x)+','+f(y) for x,y in list(F.exterior.coords)[:-1])+' Z'
print('valid',E.is_valid,'largest gap edge-hole',max(LineString(P+P[:1]).distance(__import__("shapely").Point(p)) for p in ep),'fill covers hole',F.contains(hole))
s=open('out/decor.svg').read()
s=re.sub(r'(<path id="pond.garidav" [^>]*? d=")[^"]*',lambda m:m[1]+fill,s)
s=re.sub(r'<path id="pond.garidav.edge" data-layer="\w+"','<path id="pond.garidav.edge" data-layer="decorations"',s)
s=re.sub(r'(<path id="pond.garidav.edge" [^>]*? d=")[^"]*',lambda m:m[1]+edge,s)
open('out/decor.svg','w').write(s)

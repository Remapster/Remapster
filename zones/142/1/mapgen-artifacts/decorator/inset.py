import re,math,itertools
s=open('out/decor.svg').read()
from shapely.geometry import Polygon,Point
def f(m):
    pts=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',m.group(2))]
    P=Polygon(pts); best=None
    q=P.buffer(-1.5,join_style=2)
    if q.geom_type!='Polygon': q=max(q.geoms,key=lambda g:g.area)
    q=q.simplify(.4); out=[]
    for x,y in list(q.exterior.coords)[:-1]:
        c=[(a,b) for a in range(int(x)-2,int(x)+4) for b in range(int(y)-2,int(y)+4) if P.contains(Point(a,b)) and P.exterior.distance(Point(a,b))>=1.2]
        p=min(c,key=lambda p:math.dist(p,(x,y)))
        if p not in out: out.append(p)
    Q=Polygon(out); print(m.group(1),P.area,Q.area,Q.is_valid,round(min(P.exterior.distance(Point(*p)) for p in out),2),'largest gap',round(max(Q.distance(Point(*p)) for p in q.exterior.coords),2),out)
    return m.group(0).replace(m.group(2),'M'+' L'.join('%d,%d'%p for p in out)+' Z')
s=re.sub(r'<path id="(rock-\w+)"[^>]* d="([^"]+)"',f,s)
open('out/decor.svg','w').write(s)

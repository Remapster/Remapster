import re
from shapely.geometry import Polygon
p='out/decor.svg'; s=open(p).read()
def f(m):
    pts=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    g=Polygon(pts).buffer(-2.4,join_style=2).simplify(.6)
    c=[(round(x),round(y)) for x,y in list(g.exterior.coords)[:-1]]
    c=[q for i,q in enumerate(c) if q!=c[i-1]]
    return m[1]+'M'+' L'.join('%d,%d'%q for q in c)+' Z"'
s,n=re.subn(r'(<path id="lava-[^>]*? d=")([^"]*)"',f,s); print(n)
open(p,'w').write(s)

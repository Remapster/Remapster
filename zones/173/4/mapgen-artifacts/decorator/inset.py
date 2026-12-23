import re
from shapely.geometry import Polygon
s=open('out/decor.svg').read()
def f(m):
    p=Polygon([tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',m[2])]).buffer(-1.8,join_style=2)
    return m[1]+'M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in list(p.exterior.coords)[:-1])+' Z"'
s=re.sub(r'(id="chasm-[^>]* d=")([^"]+)"',f,s)
open('out/decor.svg','w').write(s)

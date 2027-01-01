import re
from shapely.geometry import Polygon
s=open('out/drawing.svg').read()
g=lambda i:re.search(rf'id="{i}"[^>]* d="([^"]+)"',s).group(1)
P=lambda r:Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',r)])
rings=[P(r) for r in g('floor-1').split('M') if r.strip()]
for i in (1,2,3):
    w=P(g(f'wall-{i}')); n=sum(r.contains(w.centroid) for r in rings)
    b=max(rings,key=lambda r:r.intersection(w).area/r.union(w).area)
    print(i,'rings round centre',n,'(even = hole); difference from wall ring',b.symmetric_difference(w).area, list(b.exterior.coords), g(f'wall-{i}'))

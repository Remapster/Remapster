import re
from shapely.geometry import Polygon
from functools import reduce
s=open('out/drawing.svg').read()
def rings(d): return [Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m)]).buffer(0) for m in re.findall(r'M[^M]*',d)]
def geom(d): return reduce(lambda a,b:a.symmetric_difference(b),rings(d))
fl={i:geom(d) for i,d in re.findall(r'<path id="(floor-\d+)"[^>]* d="([^"]*)"',s)}
for i in '76 77 78 79 80 81 240 242 245 246 65 66 67 68 pond-1 pond-2'.split():
    m=re.search(r'<path id="(?:wall-)?%s"[^>]* d="([^"]*)"'%i,s)
    if m:
        g=geom(m[1]); print(i,g.area,g.bounds,{k:round(v.intersection(g).area,1) for k,v in fl.items() if v.intersection(g).area>.1})

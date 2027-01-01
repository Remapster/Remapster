import re
from shapely.geometry import Polygon,Point
s=open('out/drawing.svg').read()
def rings(d): return [Polygon([tuple(map(float,m)) for m in re.findall(r'(-?[\d.]+)[, ](-?[\d.]+)',r)]) for r in re.split('[Zz]',d) if r.strip()]
fl=[r for f in re.findall(r'<path[^>]*id="floor[^>]*>',s) for r in rings(re.search(r' d="([^"]*)"',f)[1])]
for i in (1,2,3,85,86,87):
    w=rings(re.search(rf'id="wall-{i}"[^>]* d="([^"]*)"',s)[1])[0]
    print(i,min(w.symmetric_difference(r.buffer(0)).area for r in fl))

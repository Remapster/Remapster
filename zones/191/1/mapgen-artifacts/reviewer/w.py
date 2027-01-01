import json,re
import numpy as np
from shapely.geometry import shape,Polygon,Point
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
s=open('drawing.svg').read()
O={}
for m in re.finditer(r'<path[^>]*?id="(wall-\d+)"[^>]*>',s):
    d=re.search(r' d="([^"]*)"',m[0])[1]
    O[m[1]]=Polygon([(float(x),float(y)) for x,y in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)])
print(json.dumps(g)[:600])
holes=[]
for f in g['features']:
    sh=shape(f['geometry'])
    for p in getattr(sh,'geoms',[sh]):
        for i in p.interiors: holes.append(Polygon(i))
print(len(holes))
for h in sorted(holes,key=lambda h:-h.area):
    b=h.bounds; w=b[2]-b[0];hh=b[3]-b[1]
    if max(w,hh)>40 or h.area<25: continue
    k=[n for n,o in O.items() if o.intersection(h).area>.1*h.area]
    if not k: print(f'({h.centroid.x:.0f},{h.centroid.y:.0f}) {w:.1f}x{hh:.1f} area {h.area:.0f} NOT DRAWN')
U=unary_union(holes)
print('outlines not holes in walkable:',[(n,round(o.intersection(U).area/o.area,2)) for n,o in O.items() if o.intersection(U).area<.3*o.area])

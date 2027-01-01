import json,re,sys
from shapely.geometry import shape,Polygon,box
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'));print(d['units'])
w=unary_union([shape(f['geometry']).buffer(0) for f in d['features']])
s=open('out/drawing.svg').read()
fl=[]
for m in re.finditer(r'<path id="(floor-\d+)"[^>]* d="([^"]+)"',s):
    fl.append(Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m[2])]))
f=unary_union(fl)
for name,x in (('walkable beyond drawing',w.difference(f)),('drawing beyond walkable',f.difference(w))):
    print(name)
    g=x.buffer(-1.6).buffer(1.6)
    for p in sorted(getattr(g,'geoms',[g]),key=lambda p:(p.bounds[0]>1024,p.bounds[1])):
        if p.area>40: print([round(v) for v in p.bounds],round(p.area))

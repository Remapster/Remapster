import re
src=open('scratch/unr.py').read().split("print('--- barrier")[0]
src=src.split("print('floor area'")[0]
exec(src)
from shapely.geometry import box
o=[]
for f in json.load(open('barriers.geojson'))['features']:
    g=shape(f['geometry'])
    if g.geom_type=='MultiPoint': g=unary_union([box(p.x-2,p.y-2,p.x+2,p.y+2) for p in g.geoms])
    n=g.intersection(F).difference(W.buffer(7))
    m=n.area if n.area>0 else n.length
    if m>25:o.append((round(m),[round(v) for v in n.bounds],f['properties']['kind'],f['properties']['drop'],f['properties']['most'],n.geom_type))
for x in sorted(o,key=lambda x:-x[0]):print(x)

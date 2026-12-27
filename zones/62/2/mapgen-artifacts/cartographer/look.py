import json
from shapely.geometry import shape
w=json.load(open('walkable.geojson'))
print({k:v for k,v in w.items() if k!='features'})
for f in w['features']:
    g=shape(f['geometry']); p=f['properties']
    if g.area>25: print(p, [round(x) for x in g.bounds], round(g.area), g.geom_type, len(getattr(g,'interiors',[])))
for t in('main','lower'):
    d=json.load(open(f'heightmap.{t}.json')); print({k:(v if len(str(v))<300 else str(v)[:300]) for k,v in d.items()})

import json
from shapely.geometry import shape
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
for f in d['features']:
    g=shape(f['geometry']);p=f['properties']
    if g.area>60: print({k:(v if len(str(v))<80 else '...') for k,v in p.items()},g.geom_type,round(g.area),[round(x) for x in g.bounds],len(getattr(g,'interiors',[])))

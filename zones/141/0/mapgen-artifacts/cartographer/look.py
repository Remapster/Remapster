import json
from shapely.geometry import shape
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
print(d.keys(), len(d['features']))
for f in d['features']:
    g=shape(f['geometry']);print({k:v for k,v in f['properties'].items()},g.geom_type,[round(v) for v in g.bounds],round(g.area),len(getattr(g,'interiors',[])))

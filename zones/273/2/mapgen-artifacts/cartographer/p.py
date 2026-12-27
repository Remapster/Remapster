import json
from shapely.geometry import shape
d=json.load(open('walkable.geojson'))
print(d.keys(), {k:v for k,v in d.items() if k not in('features',)})
for f in d['features']:
    g=shape(f['geometry'])
    if g.area>100 or f['properties'].get('level')==0: print(f['properties'],g.geom_type,round(g.area),[round(x) for x in g.bounds],len(getattr(g,'interiors',[])))

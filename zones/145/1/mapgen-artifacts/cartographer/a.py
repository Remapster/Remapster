import json
from shapely.geometry import shape
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
print(d['features'][0]['properties'])
for f in d['features']:
    g=shape(f['geometry']); 
    if g.area>150: print(f['properties'].get('id'),f['properties'].get('level'),round(g.area),[round(v) for v in g.bounds],len(g.interiors) if g.geom_type=='Polygon' else g.geom_type)

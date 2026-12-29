import json
from shapely.geometry import shape
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'})
for f in g['features'][:6]:
    s=shape(f['geometry']); print(f['properties'],s.geom_type,s.bounds,s.area,len(getattr(s,'interiors',[])))
print(len(g['features']))

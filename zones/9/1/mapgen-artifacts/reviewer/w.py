import json
from shapely.geometry import shape,Point,LineString
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'},len(g['features']))
for f in g['features']:
    s=shape(f['geometry']);print(f['properties'],[round(x,1) for x in s.bounds],round(s.area,1),s.geom_type,len(getattr(s,'interiors',[])) )

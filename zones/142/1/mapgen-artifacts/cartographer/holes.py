import json
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
import re
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'}); print([ (f['geometry']['type'],{k:v for k,v in f['properties'].items() if len(str(v))<60}) for f in g['features']][:2])
for f in g['features']:
  s=shape(f['geometry'])
  for p in getattr(s,'geoms',[s]):
    if p.geom_type!='Polygon':continue
    for r in p.interiors:
      q=Polygon(r);a=q.area/2.56
      if a>3: print(round(a,1),[round(v) for v in q.bounds])

import json
from shapely.geometry import shape,box
b=box(690,1240,830,1420)
for n in('stops','barriers'):
  for f in json.load(open(n+'.geojson'))['features']:
    g=shape(f['geometry'])
    if g.intersects(b): print(n,[round(v) for v in g.bounds],f['properties'])

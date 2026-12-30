import json
from shapely.geometry import shape,Point
for f in ('walkable','reachable'):
  for x in json.load(open(f+'.geojson'))['features']:
    g=shape(x['geometry'])
    for p in ((880,565),(880,576),(891,576),(900,576),(910,576),(886,590)):
      if g.contains(Point(p)):print(f,p,x['properties'])

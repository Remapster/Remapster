import json
from shapely.geometry import shape,Point
g=json.load(open('walkable.geojson'))
for n,pts in {'928,971':[(x,971) for x in range(922,936)],'969,992':[(969,y) for y in range(984,1000)],'992,907':[(x,907) for x in range(985,1000)],'1148,992':[(1148,y) for y in range(984,1001)],'971,1056':[(971,y) for y in range(1050,1064)]}.items():
  print(n,[[f['properties']['level'] for f in g['features'] if shape(f['geometry']).buffer(0).contains(Point(p))] for p in pts])

import json
for f in ['walkable.geojson','reachable.geojson']:
  for x in json.load(open(f))['features'][:3]: print(f,x['properties'])

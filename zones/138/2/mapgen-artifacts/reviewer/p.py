import json
for n in ('reachable.geojson',):
  for f in json.load(open(n))['features']:
    print(f['geometry']['type'],{k:str(v)[:150] for k,v in f['properties'].items()})

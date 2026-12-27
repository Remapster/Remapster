import json
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
for f in d['features'][:12]: print(f['properties'], f['geometry']['type'])

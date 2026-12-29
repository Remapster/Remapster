import json,collections
d=json.load(open('walkable.geojson'))
print({k:(v if k!='features' else len(v)) for k,v in d.items()})
for f in d['features'][:4]: print(f['properties'], f['geometry']['type'])

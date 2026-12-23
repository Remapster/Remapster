import json
d=json.load(open('walkable.geojson'))
print(d.keys())
for f in d['features'][:4]: print(f['properties'], str(f['geometry'])[:200])

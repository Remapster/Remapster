import json,collections
g=json.load(open('walkable.geojson'))
print(len(g['features']))
for f in g['features'][:4]: print(f['properties'], f['geometry']['type'])

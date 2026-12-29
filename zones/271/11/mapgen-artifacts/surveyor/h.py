import json,collections
g=json.load(open('walkable.geojson'))
print(len(g['features']))
for f in g['features'][:3]: print({k:(v if len(str(v))<200 else '..') for k,v in f['properties'].items()}, f['geometry']['type'])

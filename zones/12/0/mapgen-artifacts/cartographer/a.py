import json
g=json.load(open('walkable.geojson'))
print(g.keys(), len(g['features']))
for f in g['features']:
  p=f['properties']; print(f['geometry']['type'],{k:(v if len(str(v))<60 else '..') for k,v in p.items()})

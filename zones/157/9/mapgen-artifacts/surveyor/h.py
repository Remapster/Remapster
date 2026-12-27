import json
g=json.load(open('walkable.geojson'))
print(g['features'][0]['properties'])
for f in g['features']:
    p=f['properties']; s=json.dumps(p)
    if p.get('level')==0 or p.get('piece') in (7,9): print(s[:300])

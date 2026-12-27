import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
    p=f['properties']; g=f['geometry']
    n=len(json.dumps(g))
    print({k:v for k,v in p.items()}, g['type'], n)

import json
g=json.load(open('walkable.geojson'))
for f in g['features']:
    p=dict(f['properties']); print({k:v for k,v in p.items() if not isinstance(v,(list,dict)) or len(str(v))<120})

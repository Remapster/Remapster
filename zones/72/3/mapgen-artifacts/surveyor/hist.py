import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
    p=f['properties']; print({k:v for k,v in p.items() if not isinstance(v,(list,dict)) or len(str(v))<120}, f['geometry']['type'], len(str(f['geometry'])))

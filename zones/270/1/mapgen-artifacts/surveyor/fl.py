import json
d=json.load(open('walkable.geojson'))
print(d.keys(), len(d['features']))
f=d['features'][0]; print(f['properties'])
for f in d['features']:
    p=f['properties']
    if p.get('level') not in (0,1): print({k:(v if len(str(v))<120 else '..') for k,v in p.items()})

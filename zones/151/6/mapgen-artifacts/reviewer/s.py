import json
d=json.load(open('stops.geojson'))
print({k:v for k,v in d.items() if k!='features'})
for f in d['features']:
    p=f['properties'];c=f['geometry']['coordinates']
    print(json.dumps(p)[:700],len(c),str(c)[:260])

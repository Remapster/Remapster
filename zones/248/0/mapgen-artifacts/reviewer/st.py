import json
d=json.load(open('stops.geojson'))
for f in d['features']:
    p=f['properties'];c=f['geometry']['coordinates']
    print({k:v for k,v in p.items() if k not in('id',)},c[0],c[-1])

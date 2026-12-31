import json
for f in json.load(open('stops.geojson'))['features']:
    p=f['properties'];c=f['geometry']['coordinates']
    print({k:v for k,v in p.items()},c[0],c[-1],len(c))

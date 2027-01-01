import json
for f in json.load(open('stops.geojson'))['features']:
    p=f['properties']; c=f['geometry']['coordinates']
    if p.get('kind')=='drop': print(p,c[0],c[-1])

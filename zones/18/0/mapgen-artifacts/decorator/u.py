import json
for x in json.load(open('stops.geojson'))['features']:
    p=x['properties']
    if p.get('beyond')=='ground': print(x['geometry']['coordinates'],p)

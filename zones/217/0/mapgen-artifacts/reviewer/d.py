import json
for x in json.load(open('stops.geojson'))['features']:
    if x['properties']['kind']=='drop': print(x['properties'],x['geometry']['coordinates'][0])

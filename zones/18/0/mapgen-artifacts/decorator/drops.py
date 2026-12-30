import json,collections
f=json.load(open('stops.geojson'))['features']
print(collections.Counter((x['properties']['kind'],x['properties'].get('beyond')) for x in f))
for x in f:
    p=x['properties']
    if p['kind']=='drop': print(x['geometry']['coordinates'][0],p)

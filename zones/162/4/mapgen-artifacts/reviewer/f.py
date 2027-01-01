import json
for f in json.load(open('features.geojson'))['features']:
    p=f['properties']; c=f['geometry']['coordinates']
    while isinstance(c[0],list): c=c[0]
    print(f['id'],c,{k:v for k,v in p.items() if k not in('rot',)})
print()
for f in json.load(open('stops.geojson'))['features']:
    p=f['properties']; print(f['id'],f['geometry']['coordinates'][0],p)

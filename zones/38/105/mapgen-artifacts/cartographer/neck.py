import json
for f in json.load(open('stops.geojson'))['features']:
    c=f['geometry']['coordinates']
    if any(1015<q[0]<1075 and 750<q[1]<815 for q in c): print(f['properties'].get('from'),f['properties']['stops'],c)

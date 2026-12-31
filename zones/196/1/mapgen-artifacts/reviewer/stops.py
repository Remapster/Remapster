import json
d=json.load(open('stops.geojson'))
for f in d['features']:
    p=f['properties'];c=f['geometry']['coordinates']
    while isinstance(c[0][0],list): c=c[0]
    print([round(v) for v in c[0]],[round(v) for v in c[-1]],p)

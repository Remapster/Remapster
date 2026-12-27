import json
d=json.load(open('walkable.geojson'))
r=d['features'][0]['geometry']['coordinates']
r=r[0]
print([tuple(map(round,p)) for p in r if 1540<p[0]<1660 and p[1]>955])

import json
d=json.load(open('stops.geojson'))
for f in d['features']:
    g=f['geometry'];c=g['coordinates']
    if g['type']=='LineString' and any(930<p[0]<1100 and 900<p[1]<1070 for p in c): print(f['properties'],c)

import json
d=json.load(open('stops.geojson'))
for f in d['features']:
    g=f['geometry'];c=g['coordinates']
    s=json.dumps(c)
    print(f['properties'],s[:200])

import json
for f in json.load(open('stops.geojson'))['features']:
    g=f['geometry'];c=g['coordinates']
    print(f['properties'], [[round(v) for v in p[:2]] for p in (c if g['type']=='LineString' else c[0])][:8])

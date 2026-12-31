import json
for f in json.load(open('stops.geojson'))['features']:
    g=f['geometry']; c=g['coordinates']
    pts=c if g['type']=='LineString' else [p for l in c for p in l]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    print(f['properties'], [min(xs),min(ys),max(xs),max(ys)])

import json
for f in json.load(open('stops.geojson'))['features']:
    p=dict(f['properties']); g=f['geometry']; c=g['coordinates']
    c=c if g['type']=='LineString' else sum(c,[])
    xs=[a[0] for a in c]; ys=[a[1] for a in c]
    print([round(v) for v in (min(xs),min(ys),max(xs),max(ys))], json.dumps(p)[:330])

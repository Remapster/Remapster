import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
    g=f['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    print(f['properties'])
    for p in ps:
        for i,r in enumerate(p):
            xs=[a[0] for a in r];ys=[a[1] for a in r]
            print(i,len(r),min(xs),min(ys),max(xs),max(ys))

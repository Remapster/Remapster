import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
    g=f['geometry'];P=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    print(f['properties'])
    for p in P:
        for i,r in enumerate(p):
            xs=[a[0] for a in r];ys=[a[1] for a in r]
            if max(max(xs)-min(xs),max(ys)-min(ys))>20: print(i,len(r),[int(v) for v in(min(xs),min(ys),max(xs),max(ys))])

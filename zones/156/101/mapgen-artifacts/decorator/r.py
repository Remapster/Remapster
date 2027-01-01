import json
g=json.load(open('reachable.geojson'))
for f in g['features']:
    p=f['properties'];c=f['geometry']['coordinates']
    ps=c if f['geometry']['type']=='MultiPolygon' else [c]
    for q in ps:
        for r in q:
            xs=[a[0] for a in r];ys=[a[1] for a in r]
            if len(r)>12 or (max(xs)-min(xs))>30: print(p, len(r),min(xs),min(ys),max(xs),max(ys))
            if min(xs)<760 and max(xs)>1100: print([(round(a[0]),round(a[1])) for a in r if a[1]<1024 and a[0]<1180])

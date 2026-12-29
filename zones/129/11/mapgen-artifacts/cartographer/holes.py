import json
def A(r): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/2
for f in json.load(open('walkable.geojson'))['features']:
    g=f['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in ps:
        print(f['properties'], round(A(p[0])/2.56,1))
        for h in p[1:]:
            xs=[q[0] for q in h]; ys=[q[1] for q in h]
            print('  hole yalm2',round(A(h)/2.56,1),[round(v,1) for v in (min(xs),min(ys),max(xs),max(ys))])

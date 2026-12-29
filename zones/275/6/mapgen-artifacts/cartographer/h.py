import json
g=json.load(open('walkable.geojson'))
for f in g['features']:
    p=f['properties']; geo=f['geometry']
    polys=geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']]
    def A(r): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/2/2.56
    for q in polys:
        print({k:v for k,v in p.items() if len(str(v))<80}, 'outer',round(A(q[0]),1),len(q[0]))
        for h in q[1:]: 
            xs=[a[0] for a in h]; ys=[a[1] for a in h]
            print('   hole',round(A(h),1),[round(v,1) for v in (min(xs),min(ys),max(xs),max(ys))])

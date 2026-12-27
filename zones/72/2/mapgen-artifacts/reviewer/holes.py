import json
def A(r): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:])))/2
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'})
for f in g['features']:
    G=f['geometry']; ps=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']] if G['type']=='Polygon' else []
    for p in ps:
        for h in p[1:]:
            xs=[q[0] for q in h]; ys=[q[1] for q in h]
            print(str(f['properties'])[:110],'hole',[round(v,1) for v in (min(xs),min(ys),max(xs),max(ys))],'area px2',round(A(h),1),'yalm2',round(A(h)/2.56,1))

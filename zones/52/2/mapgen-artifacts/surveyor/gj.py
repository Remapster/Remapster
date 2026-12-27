import json
d=json.load(open('walkable.geojson'))
print({k:(v if k!='features' else len(v)) for k,v in d.items()})
for f in d['features']:
    p=dict(f['properties']);g=f['geometry']
    def pts(c):
        if isinstance(c[0],(int,float)): yield c
        else:
            for x in c: yield from pts(x)
    P=list(pts(g['coordinates']));xs=[q[0] for q in P];ys=[q[1] for q in P]
    print(g['type'],[round(v,1) for v in(min(xs),min(ys),max(xs),max(ys))],str(p)[:300])

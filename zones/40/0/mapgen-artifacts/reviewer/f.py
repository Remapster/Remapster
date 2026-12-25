import json
for f in ('features.geojson','walkable.geojson'):
    d=json.load(open(f)); print(f,len(d['features']),{k:v for k,v in d.items() if k!='features'} if f[0]=='f' else '')
    def pts(c):
        if isinstance(c[0],(int,float)): yield c
        else:
            for x in c: yield from pts(x)
    for x in d['features']:
        if not x['geometry']: continue
        P=list(pts(x['geometry']['coordinates'])); xs=[p[0] for p in P]; ys=[p[1] for p in P]
        b=(min(xs),min(ys),max(xs),max(ys))
        if b[0]<1175 and b[2]>1125 and b[1]<1125 and b[3]>1090: print([round(v) for v in b],json.dumps(x['properties'])[:400])

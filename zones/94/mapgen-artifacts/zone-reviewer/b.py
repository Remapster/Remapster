import json
for m in (1,2):
    g=json.load(open(f'maps/{m}/walkable.geojson'))
    print(m,{k:v for k,v in g.items() if k!='features'},len(g['features']))
    for f in g['features'][:200]:
        def pts(c):
            if isinstance(c[0],(int,float)): yield c
            else:
                for x in c: yield from pts(x)
        p=list(pts(f['geometry']['coordinates']));xs=[q[0] for q in p];ys=[q[1] for q in p]
        if (max(xs)-min(xs))*(max(ys)-min(ys))>8000: print(f['properties'],[round(v) for v in(min(xs),min(ys),max(xs),max(ys))])

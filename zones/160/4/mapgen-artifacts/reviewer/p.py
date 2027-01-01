import json
def ins(r,x,y):
    c=False
    for (a,b),(d,e) in zip([p[:2] for p in r],[p[:2] for p in r[1:]+r[:1]]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
for fn in ['walkable.geojson','reachable.geojson']:
    for f in json.load(open(fn))['features']:
        g=f['geometry']
        for P in ([g['coordinates']] if g['type']=='Polygon' else g['coordinates']):
            for y in range(968,998,2):
                if ins(P[0],831,900): print(fn,y,''.join('#' if ins(P[0],x,y) and not any(ins(h,x,y) for h in P[1:]) else '.' for x in range(800,885)))
            for h in P[1:]:
                if ins(h,831,956): print('pond hole',[list(map(round,p[:2])) for p in h])

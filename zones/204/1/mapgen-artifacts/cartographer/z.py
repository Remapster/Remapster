import json
W={'E8':(655,1060,690,1105),'H7':(955,850,1005,875),'H6':(1020,725,1070,748)}
def pts(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for x in c: yield from pts(x)
for f in ('walkable','reachable','barriers','features'):
    d=json.load(open(f+'.geojson'))
    for i,ft in enumerate(d['features']):
        P=list(pts(ft['geometry']['coordinates']))
        for n,(a,b,c,e) in W.items():
            Q=[p for p in P if a<=p[0]<=c and b<=p[1]<=e]
            if Q: print(f,n,ft.get('id',i),json.dumps(ft['properties'])[:260],len(P),Q[:14])

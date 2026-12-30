import json
B={'k6w':(1325,705,1380,750),'k6e':(1425,740,1475,775),'j3':(1290,360,1405,430)}
def pts(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for x in c: yield from pts(x)
for f in ('stops','reachable','walkable','barriers'):
    d=json.load(open(f+'.geojson'))
    print(f,len(d['features']))
    for k,b in B.items():
        for g in d['features']:
            P=list(pts(g['geometry']['coordinates']))
            n=[p for p in P if b[0]<=p[0]<=b[2] and b[1]<=p[1]<=b[3]]
            if n: print(' ',k,g.get('id'),{a:c for a,c in g['properties'].items() if a not in('h',)},'x',min(p[0] for p in n),max(p[0] for p in n),'y',min(p[1] for p in n),max(p[1] for p in n))

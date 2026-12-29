import json
g=json.load(open('walkable.geojson'))
def pts(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for x in c: yield from pts(x)
for f in g['features']:
    p=f['properties']
    P=list(pts(f['geometry']['coordinates']));u=[a[0] for a in P];v=[a[1] for a in P]
    if p.get('h') and p['h'][0]<-21.5: print(p,[round(x,1) for x in (min(u),min(v),max(u),max(v))])

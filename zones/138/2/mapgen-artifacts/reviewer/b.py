import json
for f in json.load(open('barriers.geojson'))['features']:
    s=[];
    def w(c):
        if isinstance(c[0],(int,float)): s.append(c)
        else: [w(x) for x in c]
    w(f['geometry']['coordinates'])
    for y0,y1 in((840,856),(874,888),(1096,1112),(1128,1144)):
        q=[p for p in s if 990<=p[0]<=1006 and y0<=p[1]<=y1]
        if q: print(y0,y1,q[:8],{k:str(v)[:60] for k,v in f['properties'].items()})
def inside(p,r):
    c=False
    for a,b in zip(r,r[1:]):
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
for i,f in enumerate(json.load(open('reachable.geojson'))['features']):
    g=f['geometry']['coordinates']
    for p in((992,880),(1020,880),(1104,930),(1056,900),(1104,1060),(1020,1104)):
        if inside(p,g[0]) and not any(inside(p,h) for h in g[1:]): print(p,i,f['properties'])

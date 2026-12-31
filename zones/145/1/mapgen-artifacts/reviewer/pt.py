import json
def inr(p,r):
    x,y=p;c=False
    for i in range(len(r)):
        (a,b),(d,e)=r[i-1][:2],r[i][:2]
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
def hit(d,p):
    o=[]
    for f in d['features']:
        g=f['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
        for q in ps:
            if inr(p,q[0]) and not any(inr(p,h) for h in q[1:]): o.append((f['properties'].get('by'),f['properties'].get('doubtful'),f['properties']['level'],f['properties'].get('h')))
    return o
R=json.load(open('reachable.geojson'));W=json.load(open('walkable.geojson'))
for n,y0,y1,x0,x1 in [('F4/5',536,612,798,836),('F6',796,868,798,832),('H6',796,868,988,1024),('G10',1246,1314,834,866)]:
    print(n,x0,x1)
    for y in range(y0,y1,4): print(y,''.join('R' if hit(R,(x+.1,y+.1)) else 'w' if hit(W,(x+.1,y+.1)) else '.' for x in range(x0,x1,2)))

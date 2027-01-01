import json
def polys(f):
    for ft in json.load(open(f))['features']:
        g=ft['geometry']; c=g['coordinates']
        for p in ([c] if g['type']=='Polygon' else c if g['type']=='MultiPolygon' else []): yield p
def inr(r,x,y):
    k=False
    for (a,b),(c,d) in zip([q[:2] for q in r],[q[:2] for q in r[1:]+r[:1]]):
        if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a: k=not k
    return k
W=list(polys('walkable.geojson')); R=list(polys('reachable.geojson'))
hit=lambda P,x,y:any(inr(p[0],x,y) and not any(inr(h,x,y) for h in p[1:]) for p in P)
print(len(W),len(R),[len(p)-1 for p in R])
# rows across each doorway; W walkable+reached, w walkable only, . neither
for n,x,y,v in [(1,1120,1096,0),(2,1120,1144,0),(3,1120,1160,0),(4,1120,1208,0),(5,992,1224,0),(6,992,1272,0),(7,904,1248,1),(8,952,1248,1)]:
    for o in(-10,-3,0,3,10):
        print(n,o,''.join('W' if hit(R,*p) else 'w' if hit(W,*p) else '.' for p in [((x+o,y+t/2) if v else (x+t/2,y+o)) for t in range(-22,23)]))

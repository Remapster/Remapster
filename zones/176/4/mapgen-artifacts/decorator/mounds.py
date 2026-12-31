import json,re
def rings(f):
    for x in json.load(open(f))['features']:
        g=x['geometry']
        if g['type']=='Polygon': yield g['coordinates']
        elif g['type']=='MultiPolygon': yield from g['coordinates']
def inr(p,r):
    c=False
    for a,b in zip(r,r[1:]+r[:1]):
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
W=list(rings('walkable.geojson'));R=list(rings('reachable.geojson'))
print('sample coords',W[0][0][:2])
def on(p,P): return any(inr(p,q[0]) and not any(inr(p,h) for h in q[1:]) for q in P)
for i,x,y,r in re.findall(r'id="(mound-\d+)".*?cx="(\d+)" cy="(\d+)" r="(\d+)"',open('out/decor.svg').read()):
    x,y,r=int(x),int(y),int(r)
    pts=[(x+a+.1,y+b+.1) for a in range(-r,r+1) for b in range(-r,r+1) if a*a+b*b<=r*r]
    print(i,x,y,*(round(sum(on(p,P) for p in pts)/len(pts),2) for P in (W,R)))

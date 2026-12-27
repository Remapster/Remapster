import json
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
def pts(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for x in c: yield from pts(x)
def inside(x,y,r):
    s=False
    for (a,b),(c,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(c-a)*(y-b)/(e-b)+a: s=not s
    return s
for f in d['features']:
    g=f['geometry']; P=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
    for p in P:
        rs=[[tuple(q[:2]) for q in r] for r in p]
        hit=[c for c in [(252,236),(251,235),(253,236),(253.5,235.5),(252,237.5),(252,240)] if inside(*c,rs[0]) and not any(inside(*c,h) for h in rs[1:])]
        if hit: print(hit,str(f['properties'])[:400])
        for h in rs[1:]:
            xs=[q[0] for q in h]; ys=[q[1] for q in h]
            if 247<min(xs) and max(xs)<258 and 231<min(ys) and max(ys)<242: print('hole',min(xs),min(ys),max(xs),max(ys))

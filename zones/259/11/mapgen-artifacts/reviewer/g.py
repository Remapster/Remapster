import json
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'}, len(g['features']))
def inside(x,y,r):
    c=False
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: c=not c
    return c
for f in g['features']:
    G=f['geometry']; P=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']] if G['type']=='Polygon' else []
    for x,y in((924,1012),(924,1140),(1180,1012),(1180,1140)):
        for s in(1,4):
            for p in P:
                if inside(x/s,y/s,[q[:2] for q in p[0]]) and not any(inside(x/s,y/s,[q[:2] for q in h]) for h in p[1:]): print((x,y),'scale',s,str(f['properties'])[:300])

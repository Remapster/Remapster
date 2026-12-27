import json
def inside(p,r):
    x,y=p;c=False
    for (a,b),(d,e) in zip(r,r[1:]+r[:1]):
        if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a:c=not c
    return c
for m,xs in ((1,range(724,740)),(2,range(1166,1180))):
    d=json.load(open(f'maps/{m}/walkable.geojson'))
    for x in xs:
        hit=[]
        for i,f in enumerate(d['features']):
            r=[[tuple(q[:2]) for q in ring] for ring in f['geometry']['coordinates']]
            if inside((x+.3,992.1),r[0]) and not any(inside((x+.3,992.1),h) for h in r[1:]): hit.append((i,f['properties']['h']))
        print(m,x,hit)

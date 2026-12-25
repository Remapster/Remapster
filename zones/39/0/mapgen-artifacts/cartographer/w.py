import json
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
def rings(g):
    return [g['coordinates']] if g['type']=='Polygon' else g['coordinates']
pts={'K5 beyond':(1470,670),'K5 inner':(1475,730),'G9 beyond fence':(925,1115),'G9 main':(920,1075),'G9 way':(890,1168),'L11 beyond':(1605,1400),'M10 main':(1630,1270),'B8':(240,1008),'B8 end':(268,1000),'beach':(270,940)}
def inr(p,r):
    x,y=p;c=False
    for (a,b),(e,f) in zip([q[:2] for q in r],[q[:2] for q in r[1:]+r[:1]]):
        if (b>y)!=(f>y) and x<(e-a)*(y-b)/(f-b)+a:c=not c
    return c
for f in d['features']:
    P=f['properties']; hit=[]
    for poly in rings(f['geometry']):
        for n,p in pts.items():
            if inr(p,poly[0]) and not any(inr(p,h) for h in poly[1:]): hit.append(n)
    a=[q for poly in rings(f['geometry']) for q in poly[0]]
    if hit or len(a)>150: print({k:v for k,v in P.items()},hit,[round(min(q[0] for q in a)),round(min(q[1] for q in a)),round(max(q[0] for q in a)),round(max(q[1] for q in a))])

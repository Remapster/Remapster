import json
g=json.load(open('walkable.geojson'))
def inr(p,r):
    c=False
    for i in range(len(r)):
        (x1,y1),(x2,y2)=r[i][:2],r[i-1][:2]
        if (y1>p[1])!=(y2>p[1]) and p[0]<(x2-x1)*(p[1]-y1)/(y2-y1)+x1: c=not c
    return c
for f in g['features']:
    print({k:v for k,v in f['properties'].items()})
for p in [(263,263),(262.5,265.5),(263.3,259.5),(265,267.5),(268,269.5),(270,270),(260,263),(260.5,267),(274,270),(260,217),(232.2,256)]:
    h=[]
    for f in g['features']:
        q=f['geometry']; ps=q['coordinates'] if q['type']=='MultiPolygon' else [q['coordinates']]
        for r in ps:
            if inr(p,r[0]) and not any(inr(p,k) for k in r[1:]): h.append(f['properties'].get('id') or f['properties'].get('level'))
    print(p,h)

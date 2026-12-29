import json
g=json.load(open('walkable.geojson'))
def inr(p,r):
    c=False
    for (a,b),(d,e) in zip(r,r[1:]):
        if (b>p[1])!=(e>p[1]) and p[0]<(d-a)*(p[1]-b)/(e-b)+a: c=not c
    return c
for f in g['features']:
    geo=f['geometry']; ps=geo['coordinates'] if geo['type']=='MultiPolygon' else [geo['coordinates']]
    print(f['properties'],len(ps))
    for p in ps:
        for r in p[1:]:
            xs=[q[0] for q in r]; ys=[q[1] for q in r]
            print(' hole',round(min(xs)),round(min(ys)),round(max(xs)),round(max(ys)))

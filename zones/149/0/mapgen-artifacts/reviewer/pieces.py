import json
g=json.load(open('walkable.geojson'))
def area(r): return abs(sum(a*e-d*b for (a,b),(d,e) in zip(r,r[1:]))/2)*.390625
def pin(p,r):
    c=False
    for (a,b),(d,e) in zip(r,r[1:]):
        if (b>p[1])!=(e>p[1]) and p[0]<(d-a)*(p[1]-b)/(e-b)+a: c=not c
    return c
L=[]
for f in g['features']:
    P=f['geometry']['coordinates']; P=[P] if f['geometry']['type']=='Polygon' else P
    for poly in P: L.append((f['properties'],poly))
for q in [(774,1118),(776,1124),(780,1122),(785,1122),(790,1120),(800,1100)]:
    print(q,[(p['piece'],p['level'],p['h']) for p,poly in L if pin(q,poly[0]) and not any(pin(q,h) for h in poly[1:])])
for p,poly in L:
    a=area(poly[0])
    if a>60:
        xs=[v[0] for v in poly[0]]; ys=[v[1] for v in poly[0]]
        print(p['piece'],p['level'],p['h'],round(a),[round(v) for v in (min(xs),min(ys),max(xs),max(ys))])

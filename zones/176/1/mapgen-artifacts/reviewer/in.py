import json,sys
def inside(r,x,y):
    c=False
    for (x1,y1),(x2,y2) in zip([p[:2] for p in r],[p[:2] for p in r[1:]+r[:1]]):
        if (y1>y)!=(y2>y) and x<(x2-x1)*(y-y1)/(y2-y1)+x1: c=not c
    return c
P=[tuple(map(float,a.split(','))) for a in sys.argv[2:]]
d=json.load(open(sys.argv[1]))
for x,y in P:
    out=[]
    for f in d['features']:
        g=f['geometry']; cs=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        for c in cs:
            if inside(c[0],x,y) and not any(inside(h,x,y) for h in c[1:]): out.append(f['properties'])
    print((x,y),out)

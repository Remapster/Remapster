import json
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'}.__repr__()[:800])
def pts(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for x in c: yield from pts(x)
for f in g['features'][:4]: print(f['properties'])
for f in g['features']:
    p=list(pts(f['geometry']['coordinates'])); pr=f['properties']
    b=[round(f(q[i] for q in p)) for f in (min,max) for i in (0,1)]
    if 'area' in str(pr) and b[0]>780 and b[2]<1260 or pr.get('level')==0: print(b,pr) if (pr.get('level')==0) else None

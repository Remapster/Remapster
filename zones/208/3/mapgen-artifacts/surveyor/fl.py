import json
d=json.load(open('walkable.geojson'))
f=d['features'][0]; print(f['properties'])
def pip(x,y,r):
    c=False
    for (a,b),(e,g) in zip(r,r[1:]):
        if (b>y)!=(g>y) and x<(e-a)*(y-b)/(g-b)+a: c=not c
    return c
for f in d['features']:
    g=f['geometry']; ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    if f['properties'].get('level')==0:
        for p in ps:
            print(len(p),'rings; holes over 5 m.u.:')
            for r in p[1:]:
                a=abs(sum(x*w-z*y for (x,y),(z,w) in zip(r,r[1:])))/2
                if a>5: print(a,min(q[0] for q in r),min(q[1] for q in r))
        print([any(pip(x,y,p[0]) for p in ps) for x,y in [(176,208),(208,272),(170.5,208)]])

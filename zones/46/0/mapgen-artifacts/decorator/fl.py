import json
d=json.load(open('walkable.geojson'))
print(d.keys(), len(d['features']))
def pts(c):
    if isinstance(c[0],(int,float)): yield c
    else:
        for x in c: yield from pts(x)
for f in d['features']:
    P=list(pts(f['geometry']['coordinates'])); xs=[p[0] for p in P]; ys=[p[1] for p in P]
    if max(xs)>840 and min(xs)<1090 and max(ys)>1430: print(f['properties'],min(xs),min(ys),max(xs),max(ys))

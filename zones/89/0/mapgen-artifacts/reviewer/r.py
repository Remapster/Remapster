import json
B=(300,970,470,1080)
def pts(c):
    if isinstance(c[0],(int,float)): yield c[:2]
    else:
        for x in c: yield from pts(x)
for f in ('reachable.geojson','stops.geojson','barriers.geojson'):
    for g in json.load(open(f))['features']:
        p=list(pts(g['geometry']['coordinates']))
        xs=[a for a,b in p];ys=[b for a,b in p]
        if max(xs)>B[0] and min(xs)<B[2] and max(ys)>B[1] and min(ys)<B[3]:
            print(f,g['properties'],[round(v) for v in(min(xs),min(ys),max(xs),max(ys))],[q for q in p if B[0]<q[0]<B[2] and B[1]<q[1]<B[3]][:10] if len(p)<60 else len(p))

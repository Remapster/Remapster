import json
g=json.load(open('walkable.geojson'))
def area(r): return abs(sum(a*e-d*b for (a,b),(d,e) in zip(r,r[1:]))/2)*.390625
for f in g['features']:
    P=f['geometry']['coordinates']; P=[P] if f['geometry']['type']=='Polygon' else P
    for poly in P:
        for r in poly[1:]:
            a=area(r)
            if a>9:
                xs=[p[0] for p in r]; ys=[p[1] for p in r]
                print(f['properties'].get('level'),round(a),[round(v) for v in(min(xs),min(ys),max(xs),max(ys))])

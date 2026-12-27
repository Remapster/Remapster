import json
g=json.load(open('walkable.geojson'))
def area(r): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:])))/2
def per(r): return sum(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5 for a,b in zip(r,r[1:]))
fs=g['features']; print(len(fs), g.get('units'), fs[0]['properties'])
for f in fs:
    G=f['geometry']; ps=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']]
    for p in ps:
        for r in p[1:]:
            a=area(r)
            xs=[q[0] for q in r]; ys=[q[1] for q in r]
            if a>=20: print(f['properties'].get('level'),round(a),'thick',round(2*a/per(r),1),[round(v) for v in (min(xs),min(ys),max(xs),max(ys))])

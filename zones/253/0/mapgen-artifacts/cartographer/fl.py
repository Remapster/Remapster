import json
def inr(p,r):
    c=0
    for (a,b),(e,f) in zip(r,r[1:]+r[:1]):
        if (b>p[1])!=(f>p[1]) and p[0]<(e-a)*(p[1]-b)/(f-b)+a: c^=1
    return c
fs=json.load(open('walkable.geojson'))['features']
print(json.dumps(fs[0]['properties'])[:400], fs[0]['geometry']['coordinates'][0][0] if fs[0]['geometry']['type']=='Polygon' else '')
for p in [(818,y) for y in range(1160,1232,4)]+[(848,1184),(720,1180)]:
    out=[]
    for f in fs:
        g=f['geometry']; polys=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
        for q in polys:
            if inr(p,[tuple(v[:2]) for v in q[0]]) and not any(inr(p,[tuple(v[:2]) for v in h]) for h in q[1:]):
                out.append({k:v for k,v in f['properties'].items() if k in('level','id','height','z','min','max','floor','piece','heights')})
    print(p,out)

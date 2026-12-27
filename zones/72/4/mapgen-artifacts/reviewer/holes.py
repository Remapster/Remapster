import json,sys
g=json.load(open(sys.argv[1]))
def area(r): return abs(sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]+r[:1])))/2
print(g.get('units'), {k:v for k,v in g.items() if k not in('features',)})
for f in g['features']:
    ge=f['geometry']; P=[ge['coordinates']] if ge['type']=='Polygon' else ge['coordinates'] if ge['type']=='MultiPolygon' else []
    for p in P:
        for h in p[1:]:
            xs=[q[0] for q in h]; ys=[q[1] for q in h]
            print(min(xs),max(xs),min(ys),max(ys),round(area(h),2),f['properties'])

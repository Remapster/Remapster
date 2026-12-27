import json
g=json.load(open('walkable.geojson'))
print(g.keys())
def area(r): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(r,r[1:]))/2
for f in g['features'][:3]:
    c=f['geometry']; print(f['properties'],c['type'])
    polys=c['coordinates'] if c['type']=='MultiPolygon' else [c['coordinates']]
    for p in polys:
        print('outer',abs(area(p[0])),'holes',len(p)-1,sorted([round(abs(area(r)),1) for r in p[1:]])[-25:])

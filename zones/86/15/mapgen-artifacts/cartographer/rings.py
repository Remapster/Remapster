import json
P=[(992,976),(1012,1000),(940,1128),(1304,936),(1000,856),(1320,980)]
g=json.load(open('walkable.geojson'))
for f in g['features']:
    G=f['geometry']
    polys=G['coordinates'] if G['type']=='MultiPolygon' else [G['coordinates']] if G['type']=='Polygon' else []
    for p in polys:
        for ri,r in enumerate(p):
            for q in P:
                near=[(i,round(a[0]),round(a[1])) for i,a in enumerate(r) if abs(a[0]-q[0])<22 and abs(a[1]-q[1])<22]
                if near: print(f.get('id'),f['properties'].get('level'),'ring',ri,len(r),q,near)

import json
d=json.load(open('walkable.geojson'))
def rings(g):
    return [g['coordinates']] if g['type']=='Polygon' else g['coordinates']
for n,b in {'endN':(1456,639,1552,700),'endS':(1580,1376,1634,1432),'cave':(205,968,280,1016)}.items():
    print(n)
    for i,f in enumerate(d['features']):
        for poly in rings(f['geometry']):
            for k,r in enumerate(poly):
                p=[q for q in r if b[0]<=q[0]<=b[2] and b[1]<=q[1]<=b[3]]
                if p: print(' feat',i,'ring',k,len(r),[(round(q[0]),round(q[1])) for q in p][::6])

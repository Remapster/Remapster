import json
d=json.load(open('walkable.geojson'))
def rings(g):
    return [g['coordinates']] if g['type']=='Polygon' else g['coordinates']
for n,b in {'boatN':(1460,695,1486,716),'boatS':(1618,1284,1642,1302),'fence':(894,1082,940,1100)}.items():
    print(n)
    for i,f in enumerate(d['features']):
        for poly in rings(f['geometry']):
            for k,r in enumerate(poly):
                p=[q for q in r if b[0]<=q[0]<=b[2] and b[1]<=q[1]<=b[3]]
                if p: print(' feat',i,'ring',k,len(r),[(round(q[0],1),round(q[1],1)) for q in p][:30])

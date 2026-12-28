import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
    g=f['geometry'];print(f['properties'],g['type'])
    P=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in P:
        for r in p:
            a=sum(x[0]*y[1]-y[0]*x[1] for x,y in zip(r,r[1:]))/2
            print(len(r),round(a,1),r[:14] if len(r)<40 else r[:2])

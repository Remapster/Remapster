import json
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
for f in d['features']:
    g=f['geometry']; c=g['coordinates']
    ring=c[0] if g['type']=='Polygon' else c[0][0]
    xs=[p[0] for p in ring]; ys=[p[1] for p in ring]
    print(f['properties'],g['type'],len(c),min(xs),min(ys),max(xs),max(ys))

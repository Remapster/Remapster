import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
    g=f['geometry']
    ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates'] if g['type']=='MultiPolygon' else []
    for p in ps:
        for i,r in enumerate(p):
            xs=[c[0] for c in r];ys=[c[1] for c in r]
            print(f['properties'],'hole' if i else 'outer',len(r),[round(v) for v in(min(xs),min(ys),max(xs),max(ys))])

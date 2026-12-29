import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
    g=f['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    print(f.get('id'),f['properties'],len(ps),[len(p) for p in ps])
    for p in ps:
        print([q for q in p[0] if 960<=q[0]<=1015 and 915<=q[1]<=935])
        for h in p[1:]:
            xs=[q[0] for q in h];ys=[q[1] for q in h];print('hole',min(xs),min(ys),max(xs),max(ys))

import json
d=json.load(open('walkable.geojson'))
print(d['features'][0]['properties'])
for f in d['features']:
    g=f['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in ps:
        xs=[c[0] for c in p[0]];ys=[c[1] for c in p[0]]
        print({k:v for k,v in f['properties'].items() if not isinstance(v,(list,dict))},[round(v) for v in (min(xs),min(ys),max(xs),max(ys))],len(p))

import json
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
for f in d['features']:
    g=f['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    print(f.get('id'),{k:v for k,v in f['properties'].items()} )
    for p in ps:
        for i,r in enumerate(p):
            xs=[c[0] for c in r];ys=[c[1] for c in r]
            print('  ring',i,len(r),[round(v) for v in (min(xs),min(ys),max(xs),max(ys))])

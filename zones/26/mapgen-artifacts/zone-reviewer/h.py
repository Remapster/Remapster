import json
for m in (1,2,3):
    d=json.load(open(f'maps/{m}/walkable.geojson'))
    print(m,[k for k in d if k!='features'],len(d['features']))
    for f in d['features'][:60]:
        g=f['geometry'];c=g['coordinates'][0]
        if g['type']=='MultiPolygon': c=c[0]
        xs=[p[0] for p in c];ys=[p[1] for p in c]
        print({k:(v if len(str(v))<80 else '..') for k,v in f['properties'].items()},[round(v) for v in(min(xs),min(ys),max(xs),max(ys))])

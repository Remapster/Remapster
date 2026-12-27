import json
for m in ('1','15'):
    d=json.load(open(f'maps/{m}/walkable.geojson'))
    for f in d['features']:
        c=f['geometry']['coordinates']; 
        while isinstance(c[0][0],list): c=c[0]
        xs=[p[0] for p in c]; ys=[p[1] for p in c]
        print(m,f['properties'],[round(v) for v in (min(xs),min(ys),max(xs),max(ys))])

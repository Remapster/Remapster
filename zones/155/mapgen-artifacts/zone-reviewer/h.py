import json
for m in '1234':
    d=json.load(open(f'maps/{m}/walkable.geojson'))
    print('==',m,{k:v for k,v in d.items() if k!='features'}.keys(),len(d['features']))
    for f in d['features']:
        g=f['geometry'];r=g['coordinates'][0] if g['type']=='Polygon' else g['coordinates'][0][0]
        xs=[p[0] for p in r];ys=[p[1] for p in r]
        print(g['type'],[round(v) for v in(min(xs),min(ys),max(xs),max(ys))],str(f['properties'])[:260])

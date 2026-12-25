import json
g=json.load(open('walkable.geojson'))
print(g['features'][0]['properties'])
for f in g['features']:
    c=f['geometry']['coordinates']
    ps=[p for poly in (c if f['geometry']['type']=='MultiPolygon' else [c]) for r in poly[:1] for p in r]
    xs=[p[0] for p in ps]; ys=[p[1] for p in ps]
    p=f['properties']
    print([round(v) for v in(min(xs),min(ys),max(xs),max(ys))],{k:v for k,v in p.items() if not isinstance(v,(list,dict)) or len(str(v))<60})

import json
for fn in('walkable.geojson','reachable.geojson'):
    print(fn)
    for f in json.load(open(fn))['features']:
        g=f['geometry']; ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
        for p in ps:
            for k,r in enumerate(p):
                x=[a[0] for a in r];y=[a[1] for a in r]
                if k or fn[0]=='r': print('hole' if k else 'outer',[round(v) for v in(min(x),min(y),max(x),max(y))],{k:v for k,v in f['properties'].items() if len(str(v))<40})

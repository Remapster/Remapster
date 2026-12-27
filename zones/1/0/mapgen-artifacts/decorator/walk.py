import json
for f in json.load(open('walkable.geojson'))['features']:
    g=f['geometry'];ps=g['coordinates'] if g['type']=='Polygon' else [r for p in g['coordinates'] for r in p]
    print({k:v for k,v in f['properties'].items() if k not in('z',)})
    for r in ps:
        q=[p for p in r if 1100<=p[0]<=1160 and 1280<=p[1]<=1410]
        if q: print('  ',[tuple(p[:2]) for p in q][:20])

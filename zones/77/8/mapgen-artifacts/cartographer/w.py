import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
    g=f['geometry']; ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in ps:
        q=[tuple(map(round,c)) for c in p[0] if c[0]<620]
        if len(p[0])>40: print(f.get('id'),f['properties'].get('level'),q[:150])

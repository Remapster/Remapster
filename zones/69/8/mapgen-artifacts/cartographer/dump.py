import json
d=json.load(open('walkable.geojson'))
for f in d['features']:
    g=f['geometry'];p={k:v for k,v in f['properties'].items()}
    polys=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    print(p)
    for q in polys:
        for i,r in enumerate(q): print(' hole' if i else ' ring',len(r),' '.join(f'{round(x)},{round(y)}' for x,y in r))

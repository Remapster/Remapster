import json
g=json.load(open('walkable.geojson'))
for f in g['features']:
    p={k:v for k,v in f['properties'].items()}
    n=sum(len(r) for r in f['geometry']['coordinates']) if f['geometry']['type']=='Polygon' else 'multi'
    print(p,n)
    if p.get('level')==0: print(f['geometry']['coordinates'])

import json
g=json.load(open('walkable.geojson'))
print(g['features'][0]['properties'])
for f in g['features']:
    p=f['properties']; c=f['geometry']['coordinates']
    r=c[0] if f['geometry']['type']=='Polygon' else c[0][0]
    xs=[a[0] for a in r]; ys=[a[1] for a in r]
    if 222<min(xs) and max(xs)<242 and 238<min(ys) and max(ys)<258: print({k:v for k,v in p.items() if not isinstance(v,(list,dict)) or len(str(v))<60},min(xs),max(xs),min(ys),max(ys))

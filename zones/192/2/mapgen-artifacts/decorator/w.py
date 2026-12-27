import json
d=json.load(open('walkable.geojson'))
print({k:v for k,v in d.items() if k!='features'})
def h(c):
    while isinstance(c[0][0],list): c=c[0]
    return c
for f in d['features']:
    c=h(f['geometry']['coordinates']);xs=[p[0] for p in c];ys=[p[1] for p in c]
    print(f.get('id'),f['properties'],[min(xs),min(ys),max(xs),max(ys)],len(c), len(f['geometry']['coordinates']))

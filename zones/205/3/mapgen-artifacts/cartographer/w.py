import json
g=json.load(open('walkable.geojson'))
print(g.keys()); 
for f in g['features']:
    p=dict(f['properties']); c=f['geometry']['coordinates']
    if f['geometry']['type']=='Polygon': c=[c]
    xs=[a[0] for q in c for a in q[0]]; ys=[a[1] for q in c for a in q[0]]
    print(p, [round(v) for v in (min(xs),min(ys),max(xs),max(ys))], [len(q) for q in c])

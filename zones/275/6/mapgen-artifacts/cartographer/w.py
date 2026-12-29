import json
g=json.load(open('walkable.geojson'))
for f in g['features'][:1]:
    q=f['geometry']['coordinates']; q=q if f['geometry']['type']=='Polygon' else q[0]
    print([p for p in q[0] if 1060<p[0]<1245 and 1060<p[1]<1245])

import json
from shapely.geometry import shape,box
d=json.load(open('stops.geojson'))
print({k:v for k,v in d.items() if k!='features'})
for f in d['features']:
    g=shape(f['geometry'])
    if g.intersects(box(585,840,710,1080)): print(f['properties'],[tuple(round(v) for v in c) for l in getattr(g,'geoms',[g]) for c in l.coords][:14])

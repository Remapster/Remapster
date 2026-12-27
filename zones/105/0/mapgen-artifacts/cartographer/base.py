import json,numpy as np
from shapely.geometry import shape,Point
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'));print(g['units'])
P=[shape(f['geometry']).buffer(0) for f in g['features'] if f['properties']['level']==0]
s=2048/512 if 0 else 1
print([tuple(round(v) for v in p.bounds) for p in P])
u=unary_union(P)
for r in (1,2,3,4,6):
    o=u.buffer(-r)
    gs=sorted(getattr(o,'geoms',[o]),key=lambda a:-a.area)
    print(r,[(round(a.area),tuple(round(v) for v in a.bounds),len(a.interiors)) for a in gs[:9]])

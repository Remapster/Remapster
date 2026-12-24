import json
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
u=unary_union([shape(f['geometry']).buffer(0) for f in d['features']])
c=u.buffer(1.5).buffer(-1.5)
for g in getattr(c,'geoms',[c]):
  print('piece',round(g.area),[round(v) for v in g.bounds])
  for h in g.interiors:
    p=Polygon(h)
    if p.area>14: print('  hole',round(p.area),[round(v) for v in p.bounds])

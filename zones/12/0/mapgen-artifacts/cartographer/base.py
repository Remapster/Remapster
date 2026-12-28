# floor: walkable union, closed over rails/slits, thin gate leaves removed
import json
from shapely.geometry import shape
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
u=unary_union([shape(f['geometry']).buffer(0) for f in g['features']])
u=u.buffer(2,join_style=2).buffer(-2,join_style=2)
u=u.buffer(-2.5,join_style=2).buffer(2.5,join_style=2)
from shapely.geometry import Polygon
def ps(x): return list(x.geoms) if hasattr(x,'geoms') else [x]
for p in ps(u):
  p=p.simplify(1.3)
  if p.area<60: continue
  print('PIECE',int(p.area),[int(v) for v in p.bounds])
  print(' '.join(f'{x:.0f},{y:.0f}' for x,y in p.exterior.coords))
  for r in p.interiors:
    if Polygon(r).area>20: print('  HOLE',int(Polygon(r).area),' '.join(f'{x:.0f},{y:.0f}' for x,y in r.coords))

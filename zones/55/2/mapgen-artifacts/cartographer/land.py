import json
from shapely.geometry import shape
from shapely.ops import unary_union
from shapely import set_precision
fs=json.load(open('walkable.geojson'))['features']
u=unary_union([shape(f['geometry']).buffer(0) for f in fs])
u=u.buffer(1.2).buffer(-1.2)
o=u.buffer(-2.6,join_style=1).buffer(2.6,join_style=1)
o=o.simplify(1.3)
for g in sorted(getattr(o,'geoms',[o]),key=lambda g:-g.area):
    if g.area<40: continue
    print('AREA',round(g.area),[round(v) for v in g.bounds])
    for r in [g.exterior]+[i for i in g.interiors if abs(__import__('shapely').Polygon(i).area)>20]:
        print('  ring',len(r.coords),' '.join(f'{round(x)},{round(y)}' for x,y in r.coords))

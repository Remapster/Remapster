import json
from shapely.geometry import shape
from shapely.ops import unary_union
g=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
for p in getattr(g,'geoms',[g]):
    for r in p.interiors:
        from shapely.geometry import Polygon
        q=Polygon(r)
        if 14<q.area<=45:
            b=q.bounds; print(round(q.area),[round(v) for v in b],round(q.area/q.minimum_rotated_rectangle.area,2))

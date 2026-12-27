import json,shapely
from shapely.geometry import shape,Polygon
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
P=[]
for f in g['features']:
    s=shape(f['geometry']); print(f['properties'] if len(g['features'])<10 or s.area>600 else '',s.geom_type,round(s.area),[round(v) for v in s.bounds]) if s.area>200 else None
    P.append(s.buffer(0))
u=unary_union(P)
for p in getattr(u,'geoms',[u]):
    if p.area>100:
        print('piece',round(p.area),[round(v) for v in p.bounds])
        for r in sorted(p.interiors,key=lambda r:-Polygon(r).area):
            q=Polygon(r)
            if q.area>12: print('  hole',round(q.area),[round(v) for v in q.bounds], 'w~%.1f'%(2*q.area/q.length))

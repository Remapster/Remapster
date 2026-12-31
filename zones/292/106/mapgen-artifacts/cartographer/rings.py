import json
from shapely.geometry import shape,Polygon
g=json.load(open('walkable.geojson'))['features'][0]['geometry']
p=g['coordinates'][0] if g['type']=='MultiPolygon' else g['coordinates']
for i,r in enumerate(p):
    q=Polygon(r)
    s=q.buffer(8).buffer(-16).buffer(8) if i in(0,2) else q
    s=s.simplify(5 if i in (0,2) else 1.5)
    print(i,q.area/40.96,s.geom_type,len(s.exterior.coords)-1)
    print(' '.join(f'{x:.0f},{y:.0f}' for x,y in s.exterior.coords))

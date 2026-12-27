import json
from shapely.geometry import shape,Point,LineString,box
fs=[(f['properties'],shape(f['geometry'])) for f in json.load(open('walkable.geojson'))['features']]
b=box(424,1300,530,1335)
for p,g in fs:
    if not g.intersects(b): continue
    c=g.intersection(b); print(p,c.geom_type,round(c.area))
    for r in g.interiors:
        if r.intersects(b): print('  hole',[tuple(map(round,q)) for q in r.coords])
    for r in [g.exterior]: print('  ext',[tuple(map(round,q)) for q in r.coords if b.buffer(2).contains(Point(q))])
for y in range(1306,1332,2):
    print(y,[(x,[p['piece'] for p,g in fs if g.contains(Point(x,y))]) for x in range(431,445,2)])

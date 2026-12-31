import json
from shapely.geometry import shape, Point
p=Point(1456,1008)
for f in ('walkable','reachable','barriers'):
    d=json.load(open(f+'.geojson'))
    for x in d['features']:
        if not x.get('geometry'): continue
        g=shape(x['geometry'])
        if g.buffer(0 if g.geom_type.endswith('gon') else .1).intersects(p.buffer(12)): print(f,x['properties'],[round(v) for v in g.bounds],round(g.distance(p),1))

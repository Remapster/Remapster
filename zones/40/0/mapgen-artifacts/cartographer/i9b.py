import json
from shapely.geometry import shape, box, Point
b=box(1125,1090,1170,1125)
for f in ('barriers','reachable','stops','walkable'):
    d=json.load(open(f+'.geojson')); print(f,{k:v for k,v in d.items() if k!='features'})
    for x in d['features']:
        g=shape(x['geometry'])
        if f=='reachable': print(x['properties'],g.bounds,g.area,g.representative_point().wkt)
        if f=='stops' and g.intersects(b): print(x)

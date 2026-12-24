import json
from shapely.geometry import shape,Polygon
d=json.load(open('walkable.geojson'))
for f in d['features']:
    g=shape(f['geometry']);print(f['properties'],[round(x) for x in g.bounds],round(g.area),len(g.interiors))
    for r in g.interiors:
        a=Polygon(r)
        if a.area>25:print('   hole',[round(x) for x in a.bounds],round(a.area))

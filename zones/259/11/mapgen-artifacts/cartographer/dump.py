import json,re
g=json.load(open('walkable.geojson'))
from shapely.geometry import shape
p=shape(g['features'][0]['geometry']).buffer(1.2).buffer(-1.2).simplify(1.6)
for r in [p.exterior,*p.interiors]:
    print(len(r.coords),[(round(x),round(y)) for x,y in r.coords])

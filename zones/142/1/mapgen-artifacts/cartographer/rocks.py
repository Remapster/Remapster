import json
from shapely.geometry import Polygon
g=json.load(open('walkable.geojson'))['features'][0]['geometry']['coordinates']
print(g[0][:2])
for r in g[1:]:
    p=Polygon(r);b=p.bounds
    q=p.buffer(0.5).simplify(1.3)
    print([round(v) for v in b],'yalm2',round(p.area/2.56,1),[(round(x),round(y)) for x,y in q.exterior.coords][:-1])

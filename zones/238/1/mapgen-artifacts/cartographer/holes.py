import json,sys
from shapely.geometry import shape, Polygon
d=json.load(open('walkable.geojson'))
g=shape(d['features'][0]['geometry'])
hs=sorted([Polygon(h) for h in g.interiors],key=lambda p:-p.area)
out=['<svg xmlns="http://www.w3.org/2000/svg" width="2048" height="2048">']
for i,h in enumerate(hs):
    if h.area<100: continue
    c=h.representative_point()
    print(i,round(h.area),[round(x) for x in h.bounds])

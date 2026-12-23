import json,shapely
from shapely.geometry import shape
fs=json.load(open('walkable.geojson'))['features']
p=shape(fs[0]['geometry'])
H=[shapely.Polygon(r) for r in p.interiors]
H=[h for h in H if h.area>60]
for i,h in enumerate(H): print(i,round(h.area),[round(v) for v in h.bounds],len(h.exterior.coords), 'fill',round(h.area/h.convex_hull.area,2))

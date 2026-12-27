import json,shapely
from shapely.geometry import shape
fs=json.load(open('walkable.geojson'))['features']
W=shapely.union_all([shape(f['geometry']).buffer(0) for f in fs])
g=W.buffer(1.5).buffer(-3.7).buffer(2.2)
for p in sorted(g.geoms,key=lambda p:-p.area):
    if p.area>40: print(round(p.area),[round(v) for v in p.bounds],'holes',[(round(shapely.Polygon(h).area),*[round(v) for v in shapely.Polygon(h).bounds]) for h in p.interiors])

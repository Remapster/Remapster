import json
from shapely.geometry import shape,Point
pts=[(796,1126),(740,1126),(758,1114),(802,1067),(790,1054),(734,1174),(787,1135),(787,1105),(749,1135)]
for f in json.load(open('walkable.geojson'))['features']:
  s=shape(f['geometry'])
  for g in getattr(s,'geoms',[s]):
    for r in g.interiors:
      from shapely.geometry import Polygon
      q=Polygon(r)
      for p in pts:
        if q.distance(Point(p))<2 and q.area<100: print(p,[round(v,1) for v in q.bounds],round(q.area,1))

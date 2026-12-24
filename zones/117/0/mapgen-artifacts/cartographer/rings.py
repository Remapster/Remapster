import json
from shapely.geometry import shape
d=json.load(open('walkable.geojson'))
for f in d['features']:
  g=shape(f['geometry']); print(f['properties'],g.area,g.bounds,len(g.exterior.coords))
  for r in g.interiors:
    from shapely.geometry import Polygon
    p=Polygon(r); 
    if p.area>8: print('  hole',round(p.area),[round(x) for x in p.bounds],len(r.coords))

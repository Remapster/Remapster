import json
from shapely.geometry import shape
from shapely.validation import make_valid
d=json.load(open('walkable.geojson'))
for f in d['features']:
  g=make_valid(shape(f['geometry']));print(f['properties']['piece'],f['properties']['level'],f['properties']['h'],[round(x) for x in g.bounds],round(g.area))
  if f['properties']['piece']==0: 
    for r in g.interiors: 
      from shapely.geometry import Polygon
      p=Polygon(r); print('   hole',[round(x) for x in p.bounds],round(p.area))

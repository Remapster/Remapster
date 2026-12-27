import json,sys,os
b=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
d=json.load(open(b+'/walkable.geojson'))
print([k for k in d if k!='features'])
from shapely.geometry import shape
for f in d['features'][:60]:
    g=shape(f['geometry']); print(f['properties'],[round(x) for x in g.bounds],round(g.area))

import json
from shapely.geometry import shape
g=json.load(open('walkable.geojson'))
print(g.keys(), {k:v for k,v in g.items() if k!='features'} )
n=0
for f in g['features']:
    s=shape(f['geometry'])
    if s.area>60: print(f['properties'], [round(x) for x in s.bounds], round(s.area), len(getattr(s,'interiors',[])), s.geom_type); n+=1
print(len(g['features']),n)

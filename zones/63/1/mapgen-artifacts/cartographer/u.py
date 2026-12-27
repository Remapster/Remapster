import json
from shapely.geometry import shape,box
from shapely.ops import unary_union
g=json.load(open('walkable.geojson'))
print({k:v for k,v in g.items() if k!='features'})
fs=[]
for f in g['features']:
    p=f['properties']; s=shape(f['geometry']).buffer(0)
    if s.area>150: print(p,[round(x) for x in s.bounds],round(s.area))
    fs.append((p,s))

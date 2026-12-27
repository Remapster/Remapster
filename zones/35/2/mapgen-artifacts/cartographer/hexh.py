import json
from shapely.geometry import shape,Point
d=json.load(open('walkable.geojson'))
for f in d['features']:
    s=shape(f['geometry']); b=s.bounds
    if 1120<b[0] and b[2]<1180 and b[1]>540 and b[3]<610: print(f['properties'],[round(x) for x in b],round(s.area))

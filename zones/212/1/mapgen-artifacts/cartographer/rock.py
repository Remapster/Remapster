import json
from shapely.geometry import shape,Point
for fn in('walkable.geojson','reachable.geojson'):
    G=[shape(f['geometry']) for f in json.load(open(fn))['features']]
    print(fn,{p:any(g.covers(Point(p)) for g in G) for p in [(1144,1021),(1173,1024),(1022,1088),(900,1214),(1088,1044),(1088,1068),(1088,1056)]})

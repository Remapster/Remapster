import json
from shapely.geometry import shape,Point
g=[(shape(f['geometry']),f['properties']) for f in json.load(open('reachable.geojson'))['features']]
for p in [(1370,1290),(1388,1289),(1389,1288),(1390,1290),(1392,1298),(1400,1320),(1390,1350)]:
    print(p,[q for s,q in g if s.buffer(.1).contains(Point(p))])

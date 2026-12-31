import json
from shapely.geometry import shape,Point,LineString
for f in("walkable","reachable"):
    fs=[(shape(x["geometry"]),x["properties"]["level"]) for x in json.load(open(f+".geojson"))["features"]]
    for y in (1100,): 
        for x0,x1 in((820,910),(1140,1230)):
            print(f,x0,[tuple(round(v,1) for v in LineString([(x0,y),(x1,y)]).intersection(g).bounds) for g,l in fs if g.intersects(LineString([(x0,y),(x1,y)]))])
    for p in((1139,1273),(915,1278)): print(f,p,[l for g,l in fs if g.contains(Point(p))])

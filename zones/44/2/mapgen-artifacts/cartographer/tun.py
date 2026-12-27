import json
from shapely.geometry import shape,box
g=json.load(open('walkable.geojson'))
F=shape(g['features'][0]['geometry'])
# narrowest local width near each tunnel centre, by sections at angles
import math
from shapely.geometry import LineString,Point
T=[(1072,1008),(976,1008),(1072,1296),(1008,1296),(912,1200),(912,1264),(1168,1168),(1136,1200),(1136,1232),(1040,1232),(1136,1040),(1168,1072),(1136,1264),(1008,1264),(912,1040),(848,1200),(912,1136)]
for t in T:
    best=[]
    for a in range(0,180,15):
        c=math.cos(math.radians(a));s=math.sin(math.radians(a))
        L=LineString([(t[0]-60*c,t[1]-60*s),(t[0]+60*c,t[1]+60*s)]).intersection(F)
        ps=[p for p in getattr(L,'geoms',[L]) if p.distance(Point(t))<1]
        if ps: best.append((round(ps[0].length,1),a))
    print(t,F.contains(Point(t)),sorted(best)[:4])

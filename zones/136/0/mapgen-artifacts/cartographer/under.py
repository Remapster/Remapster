# floor-1 under each tower, and gaps in it or cliff lines through the old plan
import re
from shapely.geometry import Polygon,Point,LineString,box
s=open('out/drawing.svg').read()
d=re.search(r'id="floor-1".*? d="([^"]+)"',s,re.S).group(1)
rings=[[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',r)] for r in d.split('Z') if r.strip()]
f=Polygon()
for r in rings: f=f.symmetric_difference(Polygon(r).buffer(0))
T={1:((752,912),(743,880,761,925)),2:((1104,912),(1095,880,1113,925)),3:((1008,1072),(999,1040,1017,1085)),4:((1232,1040),(1200,1031,1245,1049)),5:((880,1200),(848,1191,893,1209)),6:((1072,1296),(1063,1283,1081,1328))}
W=re.findall(r'id="(wall-\d+)"[^>]*? d="([^"]+)"',s)
for k,(c,b) in T.items():
    B=box(*b); disc=Point(c).buffer(10)
    cr=[i for i,w in W if LineString([tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',w)]).intersects(B)]
    print(k,'floor under room %.2f'%(f.intersection(disc).area/disc.area),'under whole plan %.2f'%(f.intersection(B).area/B.area),'cliffs in plan box',cr)

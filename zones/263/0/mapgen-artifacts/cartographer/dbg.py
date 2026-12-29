import json,math
from shapely.geometry import shape,Polygon,LineString,box,Point
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
U=unary_union([shape(f['geometry']).buffer(0) for f in d['features']])
pg=Polygon
FILL=[
 # west arena: ring of roots, drawn to the bank behind them
 pg([(593,1132),(597,1122),(608,1118),(622,1117),(635,1117),(650,1121),(655,1133),(655,1155),(655,1165),(660,1172),(668,1176),(680,1176),(680,1185),(663,1184),(650,1181),(641,1178),(625,1178),(610,1178),(598,1176),(593,1164)]),
 pg([(685,1157),(691,1157),(691,1171),(685,1171)]),
 # hollow ends
 pg([(990,850),(999,850),(1001,853),(1005,854.5),(1010.5,854.5),(1013,860),(1010.5,866),(1005,868),(997,864.5),(995.5,867),(997,870),(990,870)]),
 pg([(1318,870),(1321,868),(1323,862),(1322,857),(1328,855),(1334,857),(1336,863),(1333,868),(1333,871),(1335,873),(1338,872),(1338,878),(1318,878)]),
 pg([(1022,1330),(1031,1330),(1032,1333),(1037,1335),(1042.5,1334),(1045,1340),(1042.5,1346),(1037,1348),(1029,1344.5),(1027,1347),(1029,1350),(1022,1350)]),
 # floor at the pond, up to its shore
 pg([(884,780),(884,783),(880,785),(877,787),(883,789),(888,793),(886,797),(892,795),(897,790),(900,785)]),
 # behind claws of roots and a thin root fence: floor goes on
 box(1014,785,1019,797),box(1300,1259,1306,1268),box(1300,1321,1306,1328),
 pg([(1202,1305),(1210,1305),(1210,1319),(1202,1319)]),
]
CUT=[box(680,860,730,922),box(1190,1022,1242,1062),box(747,1119,813,1160),
 pg([(870,785),(877,787),(883,789),(888,793),(886,797),(884,801),(884,812),(866,812),(866,785)])]
V=unary_union([U,*FILL]).buffer(2.8).buffer(-2.8-1.8).buffer(1.8)
V=V.difference(unary_union(CUT))
print([(round(p.area),[round(b) for b in p.bounds]) for p in V.geoms])
def clean(r):
    P=Polygon(r).simplify(1.1).exterior.coords[:-1]
    P=[(round(x),round(y)) for x,y in P]
    ch=True
    while ch:
        ch=False
        for i in range(len(P)):
            a,b,c=P[i-1],P[i],P[(i+1)%len(P)]
            if len(P)>4 and (math.dist(a,b)<3.2 and b not in KEEP or b==c) : 
                P.pop(i); ch=True; break
    return P
KEEP=set()
# mouths: the points of the outline on the cut lines

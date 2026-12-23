# Points are (s,t): s runs along the bridge to the south-east, t across it to the north-east.
import math,re
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
C=math.sqrt(3)/2
def P(s,t): return (round(.5*s+C*t),round(C*s-.5*t))
def d(pts,close=False): return 'M'+' L'.join('%d,%d'%p for p in pts)+(' Z' if close else '')
def R(s0,s1,t0,t1): return [(s0,t0),(s0,t1),(s1,t1),(s1,t0)]
G={}
def add(area,layer,cls,dd,id,extra=''):
    G.setdefault(area,[]).append(f'<path id="{id}" class="{cls}" data-layer="{layer}"{extra} d="{dd}"/>')
def W(area,id,pts,close=False):
    add(area,'walls','rm-s-wall_built',d([P(*p) for p in pts],close),id)
def Cv(area,id,px): add(area,'walls','rm-s-wall_built',d(px),id)
# ---- floors
Y=[(1232,314),(1232,395),(1301,395),(1301,305.5),(1283,305.5),(1247,305.5)]
wb=[P(1741,312),(1125,1363),(1109,1374),(1094,1385)]; wbs=[(1106,1399),(1122,1388),(1137,1379),P(1763,312)]
eb=[P(1741,364),(1200,1319),(1218,1311),(1232,1305)]; ebs=[(1242,1321),(1230,1326),(1215,1334),P(1763,364)]
polys=[Polygon(R(*r)) for r in [
 (896,966,334.6,353.5),(965,1119,317,371),(1093,1118,305,321),(1093,1118,367,383),
 (1118,1232,245,395),(1118,1195,394,465),(1155,1221,159,322),(1220,1247,197,306),
 (1246,1360,202,305.5),(1301,1385,318,379),(1300,1385,248,306),(1381,1445,248,517.6),
 (1381,1393,517,542),(1432,1445,517,526),(1331,1382,425,440),(1444,1502,361,427.5),(1501,1515.5,362,415),
 (1412,1426,113.6,260),(1425,1477,158.6,230),(1476,1489,122,230),(1488,1550,146,230)]]
polys.append(Polygon([(1231,245),(1231,315),(1232,314),(1247,305.5),(1250,305.5),(1250,245)]))
polys.append(Polygon([(1410,248),(1410,363),(1514,363),(1515.5,386),(1547,386),(1547,363),(1553,357),(1586,357),(1617,373.5),(1621,373.5),(1621,359),(1648,359),(1648,349),(1675,349),
  (1675,363),(1691,377),(1714,377),(1726,364),(1777,364),(1777,349),(1829,349),(1829,356),(1912,356),(1912,320),(1829,320),(1829,326),(1777,326),(1777,312),(1726,312),(1714,299),(1691,299),(1675,313),
  (1675,327),(1648,327),(1648,317),(1622,317),(1622,302.5),(1595,314),(1595,229),(1412,229)]))
street=unary_union([p.buffer(0) for p in polys]).difference(box(1301,306,1381,318)).difference(box(1311,379,1384,425)).buffer(.6,join_style=2).buffer(-.6,join_style=2).simplify(.7)
if street.geom_type!='Polygon': print('PIECES',[round(g.area) for g in street.geoms])
def F(poly):
    o=[]
    for i,r in enumerate([poly.exterior,*poly.interiors]):
        c=list(r.coords)[:-1]
        if r.is_ccw!=(i==0): c=c[::-1]
        q=[]
        for p in c:
            p=P(*p)
            if not q or q[-1]!=p:q.append(p)
        if i and Polygon(r).area<40: print('small hole',P(*c[0]),Polygon(r).area); continue
        o.append(d(q,True))
    return ' '.join(o)
fl='rm-f-floor_built'
add('artisan-bridge','floor-L0',fl,F(street),'floor-1')
add('stables-yard','floor-L0',fl,d([P(*p) for p in Y],True),'floor-2')
add('west-spiral','floor-L0',fl,d(wb+wbs+[(1158,1362)],True),'floor-3')
add('east-spiral','floor-L0',fl,d(eb+ebs+[(1184,1337)],True),'floor-4')
add('batallia-gate','context',fl,d([P(*p) for p in [(330,312),(330,376),(879,376),(879,353.5),(896,353.5),(896,334.6),(879,334.6),(879,312)]],True),'floor-5')
add('west-spiral','context',fl,d([(1094,1385),(1075,1405),(1054,1426),(1017,1469),(993,1505),(980,1529),(993,1545),(1003,1526),(1024,1488),(1058,1446),(1081,1424),(1106,1399)],True),'floor-6')
add('east-spiral','context',fl,d([(1232,1305),(1261,1293),(1291,1286),(1295,1304),(1268,1311),(1242,1321)],True),'floor-7')
# ---- walls, north to south
W('batallia-gate','wall-tbfa12',[(1093,317),(981,317),(981,299),(879,299),(879,334.6),(965,334.6),(965,317),(981,317)])
W('batallia-gate','wall-t1147c',[(1093,371),(981,371),(981,389),(879,389),(879,353.5),(965,353.5),(965,371),(981,371)])
W('batallia-gate','wall-t55f61',R(1093,1118,305,321),1)
W('batallia-gate','wall-t6c4e6',R(1093,1118,367,383),1)
W('batallia-gate','wall-te1fea',R(1016.5,1066,377,427),1)
W('artisan-bridge','wall-t52260',[(1118,383),(1118,465),(1195,465),(1195,395),(1301,395),(1301,306)])
W('artisan-bridge','wall-t5e6f9',[(1118,465),(1118,517),(1142,517),(1142,480),(1171,480),(1171,517),(1195,517),(1195,465)])
W('artisan-bridge','wall-t95e76',[(1118,305),(1118,245),(1155,245),(1155,159),(1221,159),(1221,197),(1247,197),(1247,202),(1360,202)])
W('artisan-bridge','wall-t41c12',[(1221,197),(1221,246)])
W('artisan-bridge','wall-t35157',[(1155,159),(1093.5,159),(1093.5,183),(1130,183),(1130,211.7),(1093.5,211.7),(1093.5,234),(1155,234)])
W('artisan-bridge','wall-t7c4f7',R(1240,1290,424,474),1)
W('artisan-bridge','wall-taa00b',R(1301,1381,306,318),1)
W('artisan-bridge','wall-t14852',[(1349,306),(1349,293),(1363,293),(1363,306)])
W('artisan-bridge','wall-ted94b',R(1349,1363,254,267),1)
W('stables-yard','wall-t74754.1',[(1232,395),(1232,373)])
W('stables-yard','wall-t74754',[(1232,365),(1232,314),(1247,305.5),(1283,305.5),(1283,349),(1259,349)])
W('stables-yard','wall-t54f1a',[(1232,349),(1246,349)])
W('east-court','wall-t5ec99',[(1301,379),(1311,379),(1311,425),(1384,425),(1384,379),(1311,379)])
W('east-court','wall-t3dd11',[(1331,425),(1331,440),(1324,440),(1324,542),(1381,542),(1381,440),(1331,440)])
W('east-court','wall-tb1259',[(1381,542),(1393,542),(1393,517.6),(1432,517.6),(1432,527),(1445,527),(1445,427.5),(1502,427.5),(1502,527),(1445,527)])
W('east-court','wall-tbe4a1',[(1435,376),(1435,362),(1515.5,362),(1515.5,415),(1502,415),(1502,427.5)])
W('west-court','wall-t02eec',R(1360,1412,114,248),1)
W('west-court','wall-t6ed44',[(1412,114),(1426,114),(1426,186)])
W('west-court','wall-t9bb9f',[(1426,213),(1426,236)])
W('west-court','wall-tc26ae',[(1426,158.6),(1477,158.6)])
W('west-court','wall-t10b73',[(1477,168),(1477,122),(1550,122),(1550,229)])
W('west-court','wall-t9b372',[(1477,187),(1477,229)])
W('west-court','wall-tb1c0d',[(1489,122),(1489,146),(1550,146)])
W('west-court','wall-t4606e',[(1426,114),(1426,82),(1452,82),(1452,122),(1477,122)])
W('west-court','wall-t50d77',[(1481,122),(1481,82),(1503,82),(1503,122)])
W('temple','wall-tefcac',[(1451,248),(1451,235),(1458,229),(1595,229),(1595,314)])
W('temple','wall-tdf4e0',[(1451,299),(1451,312),(1458,319),(1463.5,319)])
W('temple','wall-tf53ff',[(1477,319),(1586,319),(1595,314),(1618,302.5),(1622,302.5),(1622,317),(1648,317),(1648,327),(1675,327),(1675,313),(1691,299),(1714,299),(1726,312),(1741,312)])
W('temple','wall-ta5795',[(1515.5,386),(1547,386),(1547,363),(1553,357),(1586,357),(1617,373.5),(1621,373.5),(1621,359),(1648,359),(1648,349),(1675,349),(1675,363),(1691,377),(1714,377),(1726,364),(1741,364)])
W('great-tower','wall-t9e1fb',[(1726,312),(1726,326)])
W('great-tower','wall-t3a8a9',[(1726,350),(1726,364)])
W('great-tower','wall-900',R(1694,1712,326,350),1)
W('great-tower','wall-taf892',[(1763,312),(1777,312),(1777,326),(1829,326),(1829,320),(1912,320),(1912,327)])
W('great-tower','wall-te4372',[(1763,364),(1777,364),(1777,349),(1829,349),(1829,356),(1912,356),(1912,349)])
Cv('west-spiral','wall-901',[P(1741,312)]+wb[1:]); Cv('west-spiral','wall-902',[P(1763,312)]+wbs[::-1][1:])
Cv('east-spiral','wall-903',[P(1741,364)]+eb[1:]); Cv('east-spiral','wall-904',[P(1763,364)]+ebs[::-1][1:])
# ---- rooms: (name, s0,s1,t0,t1, side of door, door centre, half width)
def room(n,s0,s1,t0,t1,side,c,h=4,corners=None):
    if side=='S': pts=[(s1,c-h),(s1,t0),(s0,t0),(s0,t1),(s1,t1),(s1,c+h)]
    if side=='N': pts=[(s0,c+h),(s0,t1),(s1,t1),(s1,t0),(s0,t0),(s0,c-h)]
    if side=='E': pts=[(c-h,t1),(s0,t1),(s0,t0),(s1,t0),(s1,t1),(c+h,t1)]
    if corners: pts=corners
    add(f'room-{n}','interiors','rm-s-detail',d([P(*p) for p in pts]),f'floor-{n}',f' data-sub-area="{n}"')
room(443,1159,1229,319,383,'S',369)
room(444,1446,1512,369.5,409,'N',389)
room(445,1315.5,1381,330.5,370,'S',350)
room(446,1490,1540,150,221,'N',178)
room(447,1137,1177,416,457,'W',1157,corners=[(1153,416),(1137,416),(1137,457),(1177,457),(1177,416),(1161,416)])
room(448,0,0,0,0,'E',0,corners=[(1185,208),(1165,208),(1165,168),(1200,168),(1214,179),(1214,196),(1204,208),(1193,208)])
room(449,1480,1571,244,304,'N',274,5)
room(450,1295,1352,206.5,246,'E',1323.5)
room(451,1227,1284,206.5,246,'E',1256)
room(452,1128,1167,252,309.5,'S',280.7)
names={'batallia-gate':'North Gate','artisan-bridge':'Artisan Bridge','stables-yard':'Stables Yard','east-court':'East Court','west-court':'West Court','temple':'Temple Terrace','great-tower':'Tower','west-spiral':'Way to Lower Jeuno','east-spiral':"Way to Ru'Lude Gardens"}
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
out=[head]
for a,n in names.items(): out.append(f'<g id="{a}" data-name="{n}">\n'+'\n'.join(G[a])+'\n</g>')
for n in range(443,453): out.append(f'<g id="room-{n}" data-name="Room {n}">\n'+'\n'.join(G[f"room-{n}"])+'\n</g>')
open('out/drawing.svg','w').write('\n'.join(out)+'\n</svg>\n')

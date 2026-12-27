import numpy as np, contourpy
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import Polygon,LineString,box,MultiLineString,Point
from shapely.ops import unary_union,linemerge,snap
from shapely import set_precision
Image.MAX_IMAGE_PIXELS=None
def L(s): return [tuple(map(float,p.split(','))) for p in s.split()]
def rings(m,off,sig=5,tol=1.2,scale=4):
    f=nd.gaussian_filter(np.pad(m,8).astype(float),sig)
    return sorted([p for p in (Polygon((l-8+.5)/scale+np.array(off)).buffer(0) for l in contourpy.contour_generator(z=f).lines(.5) if len(l)>8) if p.area>12],key=lambda p:-p.area)
def rnd(g): return set_precision(g,1.0)
R=[rnd(p.simplify(1.2)) for p in rings(np.load('scratch/r40.npy'),(560,660))]
# outer regions by a point inside; the hill in the middle is a hole
def big(g): return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>3]
OUT={}
def reg(x,y): return next(p for p in R if p.contains(Point(x,y)))
def ext(p): return Polygon(p.exterior)
main=ext(reg(760,900)); ne=ext(reg(1400,880)); west=ext(reg(676,1040)); sw=ext(reg(850,1225))
hill=next(p for p in R if 10000<p.area<16000 and p.centroid.distance(Point(905,880))<40); main=main.difference(hill)
main=rnd(unary_union([main,box(916,1180,928,1197),Polygon(L('1291,1060 1299,1060 1300,1068 1295,1071 1284,1075 1284,1069 1291,1066'))]))
sw=rnd(unary_union([sw,box(860,1206,877,1217)]))
# the small nook behind a fence on the hill's south side, left out
main=rnd(main.difference(Polygon(L('898,886 907,889 919,890 930,889 930,893 918,894 906,892 898,894'))).union(Polygon(L('906,893 918,893 918,899 906,899'))))
# narrow ways 1.3 px wider on each side, so that the two lines leave the way open
def wide(p):
    n=p.difference(p.buffer(-4.5).buffer(5.2)); return rnd(p.union(n.buffer(1.3)).buffer(1.5).buffer(-3).buffer(1.5).simplify(1.1))
main,ne,west,sw=[max(big(wide(p)),key=lambda q:q.area) for p in (main,ne,west,sw)]
def add(area,layer,cls,geom,extra='',kind='line'): OUT.setdefault(area,[]).append((layer,cls,geom,extra,kind))
F='rm-f-floor_field'
def lines(g):
    if g.is_empty: return []
    if g.geom_type=='LineString': return [g]
    g=[x for x in g.geoms if x.geom_type=='LineString']
    m=linemerge(MultiLineString(g)); return [m] if m.geom_type=='LineString' else list(m.geoms)
# exits: what lies past the zone line
ctx=[(main.intersection(box(650,740,702,830)),''),
     (Polygon(L('607,1100 601,1101 595,1106 588,1118 587,1125 583,1131 590,1132 597,1122 597,1115 602,1109 607,1109')),' data-covered="yes"'),
     (Polygon(L('767,1196 762,1195 757,1189 756,1180 750,1172 745,1171 745,1177 748,1181 748,1189 756,1198 762,1203 767,1204')),' data-covered="yes"')]
main=max(big(main.difference(box(500,700,702,812))),key=lambda p:p.area)
west=max(big(west.difference(box(500,1000,607,1200))),key=lambda p:p.area)
sw=max(big(sw.difference(box(700,1100,767,1300))),key=lambda p:p.area)
ex=[box(690,785,702.6,812),box(590,1090,607.6,1120),box(750,1190,767.6,1210)]
# covered ways
tun=max(big(ne.intersection(box(1285,960,1350,1062))),key=lambda p:p.area)
tun=rnd(tun.union(box(1291,1058,1299,1062)))
ne=max(big(ne.difference(box(1285,960,1350,1070))),key=lambda p:p.area)
main=main.difference(tun); hook=max(big(main.intersection(box(1437,1005,1475,1050))),key=lambda p:p.area)
main=max(big(main.difference(box(1437,1005,1475,1050))),key=lambda p:p.area)
mouths=[box(1349.4,960,1350.6,985),box(1288,1059,1302,1062.6),box(1436.4,1030,1437.6,1050)]
# bridges
decks=[]
for a,b in (((684,1031.5),(724,1015.5)),((876,1207),(917,1190))):
    a,b=np.array(a),np.array(b); d=(b-a)/np.hypot(*(b-a)); n=np.array([-d[1],d[0]])*3.5; a2,b2=a-d*7,b+d*7
    decks.append((Polygon([a2+n,b2+n,b2-n,a2-n]),LineString([a2+n,b2+n]),LineString([a2-n,b2-n])))
regs=unary_union([main,west,sw])
for D,e1,e2 in decks:
    k=max(big(D.difference(regs)),key=lambda p:p.area)
    add('bridges','floor-L0','rm-f-floor_built',k.buffer(.0),kind='poly')
    for e in (e1,e2): 
        l=max(lines(e.difference(regs)),key=lambda q:q.length); add('bridges','walls','rm-s-wall_built',l)
cutters=unary_union(ex+mouths+[D for D,_,_ in decks])
for area,p in (('meadows',main),('west-bank',west),('south-west-bank',sw),('eastern-vale',ne)):
    add(area,'floor-L0',F,p,kind='poly')
    for l in lines(p.boundary.difference(cutters)):
        if l.length>4: add(area,'walls','rm-s-wall',l)
for p in (tun,hook):
    add('covered-ways','floor-L0','rm-f-paper',p,kind='poly')
    for l in lines(p.boundary.difference(cutters)):
        if l.length>4: add('covered-ways','walls','rm-s-trail',l)
for (p,e),n in zip(ctx,('meadows','west-bank','south-west-bank')): add(n,'context',F,max(big(p),key=lambda q:q.area),e,'poly')
# ledges between the terraces, open at the ramps
for a,s in (('meadows','722,952 730,946 733,944 740,944 746,941'),('meadows','754,941 762,945 771,944 776,949 781,951 783,954 783,963 775,974'),
 ('meadows','921,1008 919,1003 913,996 912,988 918,982 921,976 930,976 938,973'),('meadows','947,973 954,977 963,976 969,982 973,983 976,986 975,994 978,1002'),
 ('meadows','979,1010 975,1018 975,1028 978,1034 985,1039 992,1041 1000,1038'),('meadows','1009,1037 1018,1041 1026,1040 1034,1048 1042,1052'),
 ('meadows','1198,1098 1200,1094 1200,1084 1205,1080 1209,1072 1218,1072 1225,1078 1231,1081'),
 ('meadows','1198,1106 1201,1115 1200,1127 1205,1131 1210,1136 1218,1138 1225,1137'),('meadows','1234,1136 1242,1137 1251,1136 1258,1130 1264,1127'),
 ('meadows','1050,1264 1041,1252 1040,1244 1045,1240 1049,1232 1057,1232 1066,1229'),('meadows','1074,1229 1082,1233 1091,1232 1099,1240 1104,1242'),
 ('eastern-vale','1466,848 1457,859 1455,862 1456,868 1453,876'),('eastern-vale','1453,886 1456,894 1456,902 1461,906 1467,911 1475,911 1486,904')):
    l=LineString(L(s)); w=main.boundary if a=='meadows' else ne.boundary
    c=list(l.coords)
    for i in (0,-1):
        q=Point(c[i]); 
        if q.distance(w)<7:
            t=w.interpolate(w.project(q)); c[i]=(t.x,t.y)
    add(a,'walls','rm-s-wall',LineString(c),' LEDGE')
# hut
add('hut','floor-L0','rm-f-floor_built',Polygon(L('920,773 933,773 933,781 920,781')),kind='poly')
add('hut','interiors','rm-s-room',LineString(L('920,776 920,773 933,773 933,781 930,781')),' data-sub-area="hut"')
add('hut','interiors','rm-s-room',LineString(L('926,781 920,781 920,779')),' data-sub-area="hut"')
# coast
C=['1050,1291 1044,1300 1046,1313 1040,1324 1027,1333 1016,1342 1011,1356 1000,1364 987,1372 983,1385 980,1396 984,1412 981,1437 983,1463 983,1480 984,1494 976,1496 961,1495 951,1507 956,1534 940,1529 914,1520 905,1496 888,1496 873,1516 855,1530 851,1549 831,1557 813,1543 811,1516 809,1496 789,1487 780,1471 787,1457 799,1449 804,1436 806,1414 812,1399 823,1395',
 '724,1396 723,1406 727,1427 725,1448 729,1477 750,1490 757,1512 766,1535 750,1527 732,1523 714,1532 698,1550 692,1568 688,1581 668,1585 646,1592 632,1582 622,1571 604,1558 591,1555 577,1562 562,1559 546,1550 528,1558 512,1565 498,1562 491,1541 478,1525 456,1514',
 '1126,1259 1133,1268 1135,1284 1143,1297 1157,1302 1172,1308 1187,1303 1200,1297 1206,1284 1211,1273 1229,1267 1245,1270 1254,1279 1258,1300 1257,1322 1260,1337 1257,1353 1262,1363 1275,1366 1291,1367 1309,1379 1324,1395 1321,1417 1299,1424 1291,1442 1287,1457 1282,1470 1294,1465 1318,1461 1322,1475 1322,1504 1338,1524 1360,1529 1374,1540 1388,1557 1383,1581 1390,1592 1410,1592 1425,1610 1448,1632 1460,1652 1476,1660 1500,1678 1525,1663 1552,1645 1570,1618 1600,1581 1615,1555 1632,1538 1646,1510 1675,1473 1678,1450 1692,1426 1725,1409 1736,1398 1760,1388 1773,1365 1770,1336 1765,1312 1777,1286 1780,1265 1792,1246 1778,1225 1768,1200 1765,1170 1745,1161 1722,1148 1705,1135 1690,1112 1675,1098 1660,1066 1648,1040 1650,1018 1665,995 1688,975 1690,960 1675,940 1660,932 1640,932 1620,920 1610,909 1580,909 1543,907 1516,900',
 '1484,828 1496,822 1512,811 1525,792 1527,758 1545,756 1580,754 1613,754 1622,737 1640,706 1665,690 1685,672 1700,663 1725,658 1745,655 1758,661 1775,650 1790,645 1826,654']
for s in C: add('coast','walls','rm-s-wall',LineString(L(s)))
add('coast','walls','rm-s-wall',Polygon(L('862,1597 884,1604 902,1619 907,1634 918,1650 925,1667 910,1664 897,1654 872,1649 858,1634 845,1614')),kind='poly')
# Blueblade Fell: the cliffs either side of the lookout
for s in ('1233,743 1230,730 1212,723 1185,714 1167,709 1152,697 1132,693 1112,684 1087,669 1062,644 1040,637 1027,630 1002,605','1264,743 1268,725 1297,713 1322,694 1362,687 1392,670 1405,662 1422,647 1432,627 1436,614 1445,602'):
    add('blueblade-fell','walls','rm-s-wall',LineString(L(s)),' data-unreached="1"')
# lagoon, river
h=np.array(Image.open('heightmap.field.webp')); ok=h[...,3]>0; h=-15.95+h[...,0]*.27333; h[~ok]=99
floors=unary_union([main,west,sw]+[d[0] for d in decks])
X0,Y0,X1,Y1=500,840,960,1408
def lev(z,seed,bx,sig):
    x0,y0,x1,y1=bx; m=h[y0*4:y1*4,x0*4:x1*4]<z; return [p for p in rings(m,(x0,y0),sig,2.0) if p.contains(Point(seed))]
riv=lev(-13,(820,1140),(X0,Y0,X1,Y1),10)[0]; rim=lev(3.5,(820,1140),(X0,Y0,X1,Y1),12)[0]
near=riv.buffer(30)
endbox=unary_union([box(500,830,600,864),box(700,1396,960,1412)])
for l in lines(rnd(riv.simplify(1.8)).boundary.difference(endbox).difference(unary_union([d[0].buffer(1) for d in decks]))):
    if l.length>14: add('river','walls','rm-s-wall',l,' data-unreached="1"')
RIM=rnd(rim.simplify(1.8)).boundary.intersection(near).difference(unary_union([endbox,floors.buffer(3.5),box(860,1300,960,1412),box(700,1330,750,1412)]))
for l in lines(RIM):
    if l.length>22: add('river','walls','rm-s-wall',l,' data-unreached="1"')
lag=lev(-10,(1150,930),(1100,870,1240,1020),8)[0]
S=LineString(L(open('scratch/shore.txt').read()))
lagoon=rnd(unary_union([lag,Polygon(S)]).simplify(1.5)).difference(main)
lagoon=max(big(lagoon),key=lambda p:p.area)
for l in lines(lagoon.boundary.difference(main.buffer(2.5))):
    if l.length>14: add('leremieu-lagoon','walls','rm-s-wall',l,' data-unreached="1"')
# write
def pt(c,close=False):
    o=[]
    for x,y in c:
        q=(int(round(x)),int(round(y)))
        if not o or q!=o[-1]: o.append(q)
    if close and o[0]==o[-1]: o.pop()
    return 'M'+' L'.join('%d,%d'%q for q in o)+(' Z' if close else '')
def d(g,k):
    if k=='line': return pt(g.coords,g.is_ring) 
    return ' '.join(pt(r.coords,True) for r in [g.exterior,*g.interiors])
names={'meadows':'Lufaise Meadows','eastern-vale':'Eastern vale','west-bank':'West bank','south-west-bank':'South-west bank','bridges':'Bridges','covered-ways':'Covered ways','hut':'Hut','coast':'Coast','river':'Rafeloux River','leremieu-lagoon':'Leremieu Lagoon','blueblade-fell':'Blueblade Fell'}
nf=nw=nl=0; s=[]
for a in names:
    s.append(f'<g id="{a}" data-name="{names[a]}">')
    for layer,cls,g,e,k in sorted(OUT[a],key=lambda t:('floor' not in t[0] and t[0]!='context')):
        if 'LEDGE' in e: nl+=1; i=f'ledge-{nl}'; e=''
        elif layer in('walls',): nw+=1; i=f'wall-{nw}'
        else: nf+=1; i=f'floor-{nf}'
        fr=' fill-rule="evenodd"' if k=='poly' and len(g.interiors) else ''
        s.append(f'<path id="{i}" class="{cls}" data-layer="{layer}"{e}{fr} d="{d(g,k)}"/>')
    s.append('</g>')
t=open('scratch/empty.svg').read().replace('</svg>','\n'.join(s)+'\n</svg>\n'); open('out/drawing.svg','w').write(t)
print({a:len(v) for a,v in OUT.items()},nf,nw,nl)

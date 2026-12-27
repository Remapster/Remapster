import json,math
from shapely.geometry import shape,Polygon,LineString,Point,MultiLineString
from shapely.ops import unary_union,linemerge,polygonize,split
import shapely
from lxml import etree
P=lambda s:Polygon([tuple(map(float,a.split(','))) for a in s.split()])
g=json.load(open('walkable.geojson'))['features']
F=unary_union([shape(g[0]['geometry']).buffer(0),shape(g[1]['geometry']).buffer(0)])
F=max(getattr(F,'geoms',[F]),key=lambda a:a.area) if F.geom_type!='Polygon' else F
F=Polygon(F.exterior,[r for r in F.interiors if Polygon(r).area>120])
F0=F
# snow shelves over 2 yalms high at the foot of the rock, and the knoll beside the south-west cave mouth, are rock
from blocks import find
sh=[c for A,d,c in find(F) if d>2 and c.distance(F.boundary)<1.5 and A>8 and not (935<c.centroid.x<950 and 1354<c.centroid.y<1390)]
F=F.difference(unary_union([c.buffer(.6) for c in sh])).difference(P('846,1415 849,1415 856,1421 852,1427 852,1432 846,1432'))
F=max(F.geoms,key=lambda a:a.area) if F.geom_type!='Polygon' else F
F=F.buffer(1.2).buffer(-2.4).buffer(1.2)
F=max(F.geoms,key=lambda a:a.area) if F.geom_type!='Polygon' else F
F=Polygon(F.exterior,[r for r in F.interiors if Polygon(r).area>120])
nh=len(F.interiors)
for it in range(4):
    op=F.buffer(-3.6).buffer(3.7); N=F.difference(op); ad=[]
    for c in getattr(N,'geoms',[N]):
        if c.area<4: continue
        t=c.buffer(.1).intersection(op); t=[q for q in getattr(t,'geoms',[t]) if q.length>1]
        far=max((a.distance(b) for a in t for b in t),default=0)
        if len(t)>1 and far>1: ad.append(c.buffer(.7)); 
    if not ad: break
    print('necks',it,[(round(a.centroid.x),round(a.centroid.y)) for a in ad]) if __name__=='__main__' else None
    F=unary_union([F]+ad)
print('holes',nh,len(F.interiors)) if __name__=='__main__' else None
pits={'west-field':P('848,999 854,1003 856,1010 854,1016 851,1019 852,1023 856,1026 854,1029 849,1031 848,1035 851,1041 855,1046 851,1051 852,1055 857,1059 855,1065 850,1070 846,1073 842,1069 840,1061 842,1056 845,1053 844,1049 839,1046 840,1040 838,1034 841,1025 845,1020 843,1016 839,1013 841,1006 844,1002'),
'south-chasm-field':P('1163,1388 1166,1383 1172,1381 1178,1380 1182,1384 1187,1385 1190,1380 1194,1385 1198,1388 1205,1385 1209,1381 1213,1384 1218,1385 1221,1380 1226,1381 1233,1383 1237,1388 1233,1393 1225,1396 1220,1394 1217,1391 1213,1392 1210,1397 1204,1396 1198,1398 1190,1396 1186,1391 1182,1391 1180,1396 1174,1396 1168,1393'),
'east-field':P('1271,1036 1275,1032 1277,1027 1281,1026 1285,1028 1285,1035 1293,1036 1292,1040 1288,1042 1281,1042 1272,1039')}
low=P('883,1351 889,1361 884,1370 886,1379 890,1389 895,1394 898,1393 902,1386 908,1381 913,1379 920,1379 920,1393 912,1396 909,1401 908,1409 908,1416 914,1420 920,1425 917,1433 917,1438 921,1443 919,1449 916,1454 911,1456 907,1451 904,1445 909,1438 908,1432 904,1421 898,1416 892,1413 884,1410 884,1400 886,1394 880,1389 874,1385 871,1379 876,1373 872,1364 873,1359 876,1353')
C=P('946,1386 940,1378 941,1370 939,1366 941,1362 946,1358 951,1355 958,1356 964,1355 970,1355 976,1359 979,1366 979,1373 972,1373 973,1366 968,1358 961,1359 955,1361 949,1362 946,1366 948,1371 946,1375 947,1380')
P1=P('920,1384 932,1386 937,1382 940,1378 946,1386 943,1389 937,1393 930,1393 920,1393')
for sp in list(pits.values())+[low,C]:
    z=sp.buffer(4); u=unary_union([F,sp]); F=unary_union([u,u.buffer(2.5).buffer(-2.5).intersection(z)])
F=F.difference(P('941,1361.9 943,1355 948,1351.5 958,1350.5 966,1350.5 973,1351 981,1360 981,1368 979.1,1368 976,1359 970,1355 964,1355 958,1356 951,1355 946,1358'))
F=max(F.geoms,key=lambda a:a.area) if F.geom_type!='Polygon' else F
F=F.difference(C.buffer(1.5).intersection(shapely.box(942,1340,990,1364)))
F=max(F.geoms,key=lambda a:a.area) if F.geom_type!='Polygon' else F
over=unary_union(list(pits.values())+[low,C,P1])
base=F.difference(over)
mouths='''798,770,798,784;798,806,798,819;714,890,728,890;810,990,824,990;862,868,862,882;906,894,919,894;994,771,994,787;1001,829,1016,829;1161,798,1176,798;990,965,990,979;1033,920,1050,920;1032,992,1049,992;1119,932,1119,946;1160,960,1176,960;809,1082,826,1082;868,1092,868,1107;961,1093,961,1107;1025,1154,1025,1168;1289,1082,1304,1082;1257,1118,1272,1118;1162,1146,1175,1146;1160,1216,1175,1216;1084,1188,1084,1203;1054,1221,1054,1236;860,1221,860,1235;905,1246,918,1246;810,1310,824,1310;868,1316,868,1331;1129,1277,1144,1277;1002,1274,1015,1274;989,1316,989,1330;1034,1343,1047,1343;1278,1317,1278,1330;1322,1373,1336,1373;1090,1413,1090,1426;1194,1434,1207,1434;738,1382,738,1394;834,1414,834,1426;1406,1446,1406,1459'''
ML=[LineString([(a,b),(c,d)]) for a,b,c,d in (map(float,m.split(',')) for m in mouths.split(';'))]
cavepts=[(844,791),(766,955),(930,855),(975,800),(1168,780),(1028,955),(1145,925),(832,1120),(990,1150),(1280,1100),(1150,1180),(1090,1245),(895,1210),(835,1275),(1135,1262),(1028,1305),(1365,1310),(1070,1420),(1235,1452),(722,1395),(798,1435),(1424,1462)]
names=['northwest-cave','west-cave','west-middle-cave','north-cave','homepoint-cave','middle-cave','east-middle-cave','chasm-cave','south-way-cave','east-field-cave','inner-cave','middle-south-cave','southwest-north-cave','southwest-middle-cave','south-field-cave','south-cave','crystal-cave','small-south-cave','southeast-small-cave','west-end-cave','southwest-passage','woh-gates-way']
regs=[]
cur=[f for q in getattr(base,'geoms',[base]) for f in polygonize(unary_union([q.boundary]+ML)) if q.contains(f.representative_point())]
for p in cur:
    if p.area<25: continue
    k=[n for n,c in zip(names,cavepts) if p.buffer(1).contains(Point(c))]
    regs.append((p,'cave' if k else 'field',k[0] if k else None))
regs+=[(low,'low','crevasse'),(C,'cave','crevasse-cave'),(P1,'p1','southwest-field')]
regs+=[(p,'pit',n) for n,p in pits.items()]
if __name__=='__main__':
    for p,t,n in regs: print(t,n,round(p.area),[round(v) for v in p.bounds],p.representative_point().coords[0],len(p.interiors))

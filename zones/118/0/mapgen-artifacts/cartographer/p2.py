import re
s=open('scratch/build.py').read()
def R(a,b,s):
    assert a in s,a
    return s.replace(a,b,1)
s=R("box(780,1200,1048,1234)","box(780,1200,1048,1234),box(1365,775,1404,822)",s)
s=R("box(816,1205,882,1226),box(908,1205,1008,1226),box(1370,816,1388,911)","box(806,1205,1010,1230),box(1370,790,1391,914)",s)
s=R("W.buffer(9).buffer(-9).intersection(b)","W.buffer(9).buffer(-9).intersection(b)",s)
s=R("box(795,1090,1025,1226),box(1285,808,1387,916)","box(795,1090,1047,1229),box(1285,808,1390,916)",s)
s=R("add(SOUTH,None,'outer-lands')","""add(SOUTH,None,'outer-lands')
from shapely.ops import nearest_points
allr=[ext]+outer
for i,a in enumerate(allr):
    for bb in allr[i+1:]:
        best=min(((Point(p).distance(Point(q)),p,q) for p in a for q in bb),key=lambda t:t[0])
        if best[0]<16 : print('join',best);add([best[1],best[2]],None,'outer-lands')
small=[Polygon(r) for r in big(W).interiors]
for h in small:
    if 30<h.area<60 and h.centroid.distance(FP.boundary)>9 and not(h.bounds[2]-h.bounds[0]>14 or h.bounds[3]-h.bounds[1]>14):
        r=rnd(h.simplify(.7).exterior.coords)
        i=min((i for i in tr if i not in used),key=lambda i:tr[i].hausdorff_distance(LineString(r)))
        add(r,i if tr[i].hausdorff_distance(LineString(r))<4 else None,'rocks');print('rock',r[0],i)
""",s)
open('scratch/build.py','w').write(s)
h=open('scratch/hand.py').read()
a=h.index("add(T('wall-tb4765'");b=h.index("# banks")
h=h[:a]+'''K='khoonta-bays'
add([(816,1217),(813,1206),(816,1200),(813,1191),(817,1181),(825,1170),(840,1165),(853,1171)],'wall-tb4765',K)
add([(853,1171),(863,1168),(872,1172),(879,1180),(884,1192),(881,1201),(882,1217)],'wall-tf6538.1',K)
add([(914,1217),(910,1195),(912,1176),(911,1160),(915,1147),(924,1136),(937,1133),(950,1139),(967,1133),(976,1125),(976,1108),(981,1105),(982,1097)],'wall-tf6538',K)
add([(1002,1096),(1003,1105),(1009,1108),(1024,1101)],'wall-t3c306',K)
add([(1024,1101),(1032,1103),(1039,1109),(1044,1128),(1040,1143)],'wall-te1134',K)
add([(1040,1143),(1043,1152),(1040,1162),(1030,1167),(1013,1172),(1011,1185),(1009,1201),(1012,1213),(1013,1230)],'wall-t96c40',K)
G='mighoya-beach'
add([(1288,853),(1297,852)],'wall-t232c6',G)
add([(1297,852),(1300,844),(1293,831),(1295,822),(1301,816),(1310,813),(1318,816),(1332,811),(1350,811),(1360,814),(1370,813),(1378,816)],'wall-t040ba.1',G)
add([(1290,874),(1298,882),(1320,883),(1325,895),(1330,908),(1350,916),(1363,912),(1380,914),(1391,914)],'wall-tdbaa9.1',G)
'''+h[b:]
a=h.index("for p in ([(1127");b=h.index("SOUTH=")
h=h[:a]+'''for p in ('M1127,888 C1142,857 1196,857 1211,888','M1144,983 C1160,954 1208,954 1224,983','M1284,950 C1298,920 1358,920 1372,950'):
    n[0]+=1;walls.append(('plains','ledge-%d'%n[0],'rm-s-slope','slopes',p,False))
'''+h[b:]
h=h.replace('(1282,1450),(1285,1430)]','(1282,1450),(1286,1426)]')
h=h[:h.index("TR([(800,1217)")]+'''for y in(1217,1225):
    TR([(780,y),(816,y)],K);TR([(882,y),(914,y)],K)
TR([(1378,780),(1378,816)],G);TR([(1387,780),(1387,816)],G)
'''
open('scratch/hand.py','w').write(h)
m=open('scratch/mouths.py').read()
m=m.replace("MOUTHS=[]","MOUTHS=[box(770,1217.5,797,1224.5)]")
m=m[:m.index(" ('khoonta-bays'")]+''' ('khoonta-bays','rm-f-paper','floor-L1',[(780,1217),(816,1217),(816,1225),(780,1225)]),('khoonta-bays','rm-f-floor_field','context',[(780,1217),(780,1225),(761,1226),(761,1218)]),
 ('khoonta-bays','rm-f-paper','floor-L1',[(882,1217),(914,1217),(914,1225),(882,1225)]),
 ('mighoya-beach','rm-f-paper','floor-L1',[(1378,780),(1387,780),(1387,816),(1378,816)]),('mighoya-beach','rm-f-floor_field','context',[(1378,780),(1387,780),(1387,748),(1378,748)])]
'''
open('scratch/mouths.py','w').write(m)

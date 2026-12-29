import json,math,sys
import numpy as np
from shapely.geometry import shape,Polygon,LineString,MultiLineString,Point,box
from shapely.ops import unary_union,linemerge
from shapely.geometry.polygon import orient
U=unary_union
fs=json.load(open('walkable.geojson'))['features']
W=U([shape(f['geometry']).buffer(0) for f in fs])
def B(*L): return U([box(*b) for b in L])
# ---- temples (ruled)
E_up=B((1229,1107,1238,1165),(1238,1117,1247,1125),(1238,1145,1247,1152))
E_lo=B((1229,1113,1238,1158),(1238,1117,1247,1125),(1238,1130,1247,1137),(1238,1139,1255,1145),(1238,1107,1255,1113),(1238,1159,1255,1165),(1229,1107,1238,1113),(1229,1158,1238,1165),
 (1254,1107,1264,1165),(1264,1107,1273,1116),(1264,1156,1273,1165),(1264,1123,1302,1130),(1277,1114,1285,1123),(1290,1114,1298,1123),(1277,1130,1285,1138),(1290,1130,1298,1138),
 (1264,1142,1290,1149),(1284,1142,1290,1175),(1284,1169,1302,1175),(1290,1148,1298,1156))
E_L1=B((1229,1113,1238,1158),(1238,1117,1247,1125),(1238,1145,1247,1152))
S_up=B((1012,1325,1069,1334),(1022,1334,1030,1343),(1034,1334,1042,1343),(1050,1334,1057,1343))
S_L1=B((1018,1325,1062,1334),(1022,1334,1030,1343),(1034,1334,1042,1343),(1050,1334,1057,1343))
S_lo=B((1012,1325,1069,1334),(1022,1334,1030,1343),(1034,1334,1042,1343),(1043,1334,1050,1351),(1012,1334,1018,1351),(1062,1334,1069,1351),
 (1012,1350,1069,1360),(1012,1360,1020,1368),(1061,1360,1069,1368),(1027,1360,1034,1398),(1019,1373,1027,1381),(1034,1373,1042,1381),
 (1046,1360,1053,1386),(1046,1380,1079,1386),(1073,1380,1079,1398),(1052,1386,1060,1394),(1079,1385,1087,1393))
octo=Polygon([(1258,1430),(1277,1430),(1277,1453),(1271,1459),(1258,1459),(1252,1453),(1252,1436)])
garden=Polygon([(1261,1436),(1267,1436),(1271,1440),(1271,1446),(1267,1450),(1261,1450),(1257,1446),(1257,1440)])
P_up=U([B((1258,1388,1271,1431),(1271,1397,1277,1421),(1271,1421,1324,1430),(1277,1430,1285,1438),(1291,1430,1299,1438)),octo])
P_L1=P_up.difference(garden).difference(box(1318,1400,1330,1470))
P_lo=U([B((1258,1388,1271,1431),(1271,1405,1286,1414),(1271,1421,1324,1430),(1291,1430,1299,1438),(1299,1430,1306,1448),(1318,1430,1324,1448),(1299,1447,1324,1456),
 (1299,1456,1307,1464),(1316,1456,1324,1464),(1232,1440,1252,1446),(1232,1440,1238,1509),(1223,1446,1232,1454),(1223,1459,1232,1467),(1261,1459,1267,1494),
 (1253,1469,1261,1477),(1267,1469,1275,1477),(1253,1482,1261,1490),(1267,1482,1275,1490)),octo])
ctxT=[box(1302,1123,1336,1130),box(1302,1169,1336,1175),box(1027,1398,1034,1432),box(1073,1398,1079,1432),box(1261,1494,1267,1528)]
T={'temple-east':U([E_up,E_lo]),'temple-south':U([S_up,S_lo]),'temple-south-east':U([P_up,P_lo])}
Tall=U(list(T.values()))
pondW=Polygon([(1258,1398),(1246,1399),(1239,1402),(1236,1406),(1234,1413),(1227,1416),(1226,1424),(1231,1433),(1236,1435),(1243,1426),(1243,1419),(1254,1417),(1258,1411)])
pondE=Polygon([(1271,1399),(1277,1397),(1280,1392),(1287,1392),(1294,1397),(1299,1402),(1299,1411),(1302,1416),(1302,1421),(1271,1421)]).difference(Tall)
spr1=Polygon([(1192,937),(1199,935),(1206,939),(1208,946),(1204,952),(1196,951),(1190,944)])
spr2=Polygon([(1449,1320),(1457,1317),(1465,1323),(1467,1331),(1460,1339),(1451,1337),(1446,1329)])
ponds=[pondW,pondE,spr1,spr2]
# ---- natural ground
G=W.difference(B((1229,1090,1345,1183),(1000,1325,1100,1430),(1243,1424,1345,1525),(1259,1421,1330,1525),(1215,1432,1262,1525),(1383,1378,1396,1391)))
G=U([G]+[p for p in ponds])
G=U([G,B((1222,1096,1229,1178),(1004,1318,1080,1325),(1245,1412,1262,1424),(1300,1410,1330,1421)), box(1251,1380,1277,1425)])
tips=[(754,1002,762,1010),(622,1138,630,1146),(970,1158,978,1168),(1106,1452,1114,1458),(1350,1294,1358,1302),(1454,1266,1462,1274)]
G=G.buffer(3).buffer(-4).buffer(1).difference(box(743,997,750,1006))
G=U([G]+[box(*t).buffer(-2).buffer(2) for t in tips]).buffer(1).buffer(-1)
G=max(G.geoms,key=lambda g:g.area) if G.geom_type!='Polygon' else G
holes=[h for h in G.interiors if Polygon(h).area>24]
def snap(r,tol):
    p=Polygon(r).simplify(tol); c=[(round(x),round(y)) for x,y in p.exterior.coords]
    o=[c[0]]
    for q in c[1:]:
        if q!=o[-1]: o.append(q)
    q=Polygon(o); return q if q.is_valid else max(getattr(q.buffer(0),'geoms',[q.buffer(0)]),key=lambda g:g.area)
G=snap(G.exterior,1.1)
trunks=[]
for h in holes:
    p=snap(h,1.0)
    if any(p.intersects(q.buffer(2)) for q in ponds): continue
    print('hole',[round(v) for v in p.bounds],round(p.area)); trunks.append(p)
G=G.difference(U(trunks)).difference(Tall)
G=max(G.geoms,key=lambda g:g.area) if G.geom_type!='Polygon' else G
# ---- exits: half-planes within a box
def half(px,py,ang,bx):
    a=math.radians(ang);d=(math.cos(a),math.sin(a));n=(-d[1],d[0]);L=900
    return Polygon([(px+n[0]*L,py+n[1]*L),(px-n[0]*L,py-n[1]*L),(px-n[0]*L+d[0]*L,py-n[1]*L+d[1]*L),(px+n[0]*L+d[0]*L,py+n[1]*L+d[1]*L)]).intersection(box(*bx))
cuts=[half(736,880,180,(660,830,737,900)),half(640,944,180,(600,900,641,960)),half(552,1203,180,(500,1180,553,1230)),half(640,1392,180,(580,1370,641,1430)),
 half(942,785,235.4,(830,670,1000,815)),half(1108,715,332.4,(1090,600,1190,745)),box(1320,928,1420,960)]
def rnd(g):
    from shapely import set_precision
    return set_precision(g,1.0)
ctx=[]
for c in cuts:
    q=rnd(G.intersection(c)); ctx.append(max(q.geoms,key=lambda g:g.area) if q.geom_type!='Polygon' else q)
main=rnd(G.difference(U([c.buffer(0.01) for c in cuts])))
main=max(main.geoms,key=lambda g:g.area) if main.geom_type!='Polygon' else main
C=U(ctx)
# ---- caves from the lower trim
caveA=[(1204,1084),(1205,1093),(1202,1099),(1198,1103),(1189,1109),(1181,1108),(1177,1110),(1177,1120),(1174,1120),(1173,1116),(1168,1117),(1163,1115),(1155,1115),(1155,1111),(1162,1111),(1160,1104),(1155,1102),(1158,1097),(1163,1096),(1163,1086),(1166,1083),(1158,1077),(1150,1077),(1145,1077),(1142,1081),(1136,1082),(1133,1078),(1138,1073),(1147,1071),(1156,1071),(1166,1073),(1173,1083),(1172,1093),(1168,1099),(1170,1104),(1180,1100),(1187,1099),(1190,1102),(1197,1093),(1197,1085)]
caveB=[(1332,1372),(1332,1381),(1328,1387),(1329,1392),(1335,1391),(1342,1387),(1348,1388),(1356,1392),(1362,1389),(1372,1387),(1378,1387),(1382,1390),(1386,1384),(1390,1383),(1394,1385),(1395,1388),(1391,1392),(1386,1394),(1381,1396),(1373,1396),(1365,1392),(1357,1399),(1353,1400),(1346,1397),(1338,1396),(1337,1402),(1336,1408),(1333,1408),(1332,1403),(1327,1405),(1323,1403),(1315,1403),(1315,1400),(1322,1400),(1320,1393),(1315,1390),(1317,1384),(1323,1383),(1325,1373)]
def hexa(x,y): return Polygon([(x-3,y),(x-1,y-3),(x+2,y-3),(x+3,y),(x+2,y+3),(x-1,y+3)])
shafts=[hexa(1166,1096),hexa(1170,1108),hexa(1326,1384),hexa(1330,1396)]
trail_floor=[('caves',Polygon(caveA)),('caves',Polygon(caveB)),
 ('swamp-north',Polygon([(941,934),(934,944),(934,947),(939,950),(944,945),(947,934)])),
 ('swamp-south',Polygon([(960,1069),(968,1072),(973,1070),(982,1064),(990,1069),(999,1069),(1002,1077),(988,1075),(978,1074),(970,1077),(960,1075)]))]
trails=[('caves',caveA),('caves',caveB),('swamp-north',[(941,934),(934,944),(934,947)]),('swamp-north',[(947,934),(944,945),(939,950)]),
 ('swamp-south',[(960,1069),(968,1072),(973,1070),(982,1064),(990,1069),(999,1069)]),('swamp-south',[(960,1075),(970,1077),(978,1074),(988,1075),(1002,1077)])]
ledges=[('caves',[(1197,1069),(1199,1077),(1197,1085)]),('caves',[(1200,1064),(1203,1070),(1204,1077),(1204,1084)]),
 ('caves',[(1325,1357),(1327,1365),(1325,1373)]),('caves',[(1328,1352),(1331,1358),(1332,1365),(1332,1372)]),
 ('swamp-north',[(887,966),(887,957),(891,949),(899,948),(905,950),(910,948),(915,948)]),('swamp-north',[(924,947),(934,947)]),('swamp-north',[(939,950),(942,956),(941,963),(936,966),(932,970),(925,970)]),
 ('swamp-north',[(904,973),(911,973),(915,968)]),
 ('swamp-south',[(1002,1046),(1004,1052),(1004,1058),(1000,1063),(999,1069)]),('swamp-south',[(1002,1077),(1004,1081),(1004,1094)]),
 ('swamp-south',[(1011,1050),(1012,1059),(1015,1063),(1018,1069),(1018,1075),(1014,1081),(1011,1086),(1012,1092),(1014,1097)])]
trunk=Polygon([(914,943),(920,943),(923,955),(925,968),(915,968),(916,956)])
trunk_sides=[[(914,943),(916,956),(915,968)],[(920,943),(923,955),(925,968)]]
hidden=[('swamp-north',[(915,948),(924,947)],'rm-s-wall'),('swamp-north',[(915,968),(925,970)],'rm-s-wall'),
 ('temple-east',[(1229,1113),(1238,1113)],'rm-s-wall_built'),('temple-east',[(1229,1158),(1238,1158)],'rm-s-wall_built'),
 ('temple-south',[(1018,1325),(1018,1334)],'rm-s-wall_built'),('temple-south',[(1062,1325),(1062,1334)],'rm-s-wall_built'),
 ('temple-south-east',[(1318,1421),(1318,1430)],'rm-s-wall_built')]
# ---- output
out={}
n={'floor':0,'wall':0,'ledge':0}
def add(area,tag): out.setdefault(area,[]).append(tag)
def nid(k): n[k]+=1; return f'{k}-{n[k]}'
def ring(c): c=[(round(x),round(y)) for x,y in c]; c=c[:-1] if c[0]==c[-1] else c; return 'M'+' L'.join(f'{x},{y}' for x,y in c)+' Z'
def polyd(g):
    gs=getattr(g,'geoms',[g]); return ' '.join(ring(r.coords) for p in gs if p.geom_type=='Polygon' and p.area>3 for r in [p.exterior,*p.interiors])
def simp(g): return rnd(g)
def floor(area,g,layer,cls,extra=''): add(area,f'<path id="{nid("floor")}" class="{cls}" data-layer="{layer}" {extra}d="{polyd(rnd(g))}"/>')
def line(area,c,layer='walls',cls='rm-s-wall',kind='wall',extra=''):
    c=[(round(x),round(y)) for x,y in c]
    c=[p for i,p in enumerate(c) if i==0 or p!=c[i-1]]
    if len(c)<2: return
    closed=c[0]==c[-1]; d='M'+' L'.join(f'{x},{y}' for x,y in (c[:-1] if closed else c))+(' Z' if closed else '')
    add(area,f'<path id="{nid(kind)}" class="{cls}" data-layer="{layer}" {extra}d="{d}"/>')
def parts(g):
    if g.is_empty: return []
    if g.geom_type=='LineString': return [g]
    ls=[x for x in g.geoms if x.geom_type=='LineString']
    if not ls: return []
    m=linemerge(ls); return list(getattr(m,'geoms',[m]))
SH=U(shafts); PO=U([p for p in ponds]); TF=U([p for _,p in trail_floor])
cave=U([Polygon(caveA),Polygon(caveB)])
floor('jungle',main.difference(PO).difference(SH),'floor-L0','rm-f-floor_field')
for a,p in trail_floor: floor(a,p.difference(SH),'floor-L0','rm-f-paper')
for g in ctx: floor('exits',g,'context','rm-f-floor_field')
from shapely import segmentize
for g in ctxT:
    d=ring(segmentize(g,6).exterior.coords)
    add("exits",f"<path id=\"{nid('floor')}\" class=\"rm-f-floor_built\" data-layer=\"context\" d=\"{d}\"/>")
los={'temple-east':E_lo,'temple-south':S_lo,'temple-south-east':P_lo}; l1={'temple-east':E_L1,'temple-south':S_L1,'temple-south-east':P_L1}
for k in los: floor(k,los[k],'floor-L0','rm-f-floor_built'); floor(k,l1[k],'floor-L1','rm-f-floor_built')
floor('swamp-north',trunk,'floor-L1','rm-f-floor_field')
# natural walls: the edge of the ground, open at exits; temples and pond shores apart
near=Tall.buffer(1.6)
wl=main.boundary.difference(C.buffer(0.6)).difference(near)
for g in parts(wl):
    if g.length<4: continue
    m=g.interpolate(.5,normalized=True); 
    a='swamp-west' if m.x<790 and 1050<m.y<1290 else 'jungle'
    line(a,g.coords)
shore=U([p.boundary for p in ponds]).intersection(main.buffer(-1)).difference(near)
for g in parts(shore):
    if g.length>4: line('jungle' if g.centroid.y<1385 and g.centroid.x<1240 or g.centroid.x>1400 else 'temple-south-east',g.coords,cls='rm-s-water_edge')
# temple walls
opens={'temple-east':B((1228,1127,1231,1135),(1237,1139.5,1239,1144.5),(1237,1131,1239,1136)),'temple-south':B((1030,1324,1038,1327),(1043.5,1333,1049.5,1335)),
 'temple-south-east':B((1258.5,1387,1270.5,1390),(1270,1397.5,1272,1405),(1271.1,1420,1276.9,1422),(1251,1440.5,1253,1445.5),(1299.5,1429,1305.5,1431),(1261.5,1458,1266.5,1460))}
ends=U([c.buffer(0.01) for c in ctxT])
inner={'temple-east':[[(1238,1113),(1238,1159)]],'temple-south':[[(1018,1334),(1062,1334)]],
 'temple-south-east':[[(1271,1397),(1271,1421)],[(1258,1430),(1258,1430)],[(1299,1430),(1318,1430)]]}
doorsup={'temple-east':B((1237,1118,1239,1124),(1237,1146,1239,1151)),'temple-south':B((1023,1333,1029,1335),(1035,1333,1041,1335),(1051,1333,1056,1335)),'temple-south-east':B((0,0,1,1))}
for k,t in T.items():
    b=t.boundary.union(U([LineString(l) for l in inner[k] if l[0]!=l[1]])).difference(opens[k]).difference(doorsup[k]).difference(ends)
    for g in parts(b):
        if g.length>1.5: line(k,g.simplify(.3).coords,cls='rm-s-wall_built')
line('temple-south-east',garden.exterior.coords,cls='rm-s-wall_built',kind='ledge')
for a,c in trails: line(a,c,cls='rm-s-trail')
for a,c in ledges: line(a,c,kind='ledge')
for c in trunk_sides: line('swamp-north',c)
for s in shafts: line('caves',s.exterior.coords,extra='data-hole="1" ')
for a,c,k in hidden: line(a,c,'walls-hidden',k)
src=open('drawing.svg').read(); head=src[:src.rindex('</svg>')]
names={'jungle':'Jungle clearings and ways','swamp-west':'Western swamp','swamp-north':'Northern swamp','swamp-south':'Middle swamp','caves':'Caves under the clearings','temple-east':'Eastern temple','temple-south':'Southern temple','temple-south-east':'South-eastern temple','exits':'Exits'}
open('out/drawing.svg','w').write(head+''.join(f'<g id="{a}" data-name="{names[a]}">\n'+'\n'.join(out[a])+'\n</g>\n' for a in names if a in out)+'</svg>\n')
print(n)

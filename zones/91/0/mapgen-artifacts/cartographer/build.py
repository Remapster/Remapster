import re
from shapely.geometry import LineString,Polygon
S=open('walls.svg').read(); T={}
for e in re.findall(r'<path[^>]*>',S):
    i=re.search(r'id="wall-(\w+)"',e).group(1)
    T[i]=[tuple(round(float(v)) for v in p.split(',')) for p in re.findall(r'[-\d.]+,[-\d.]+',re.search(r' d="([^"]*)"',e).group(1))]
groups={k:[] for k in ['northern-field','fort','fountains','brutus-field','dietmund-field','exits']}
names={'northern-field':'Northern Field','fort':'Fort','fountains':'Fountains','brutus-field':"Brutus's Field",'dietmund-field':"Dietmund's Field",'exits':'Exits'}
def area(p):
    x=sum(a for a,_ in p)/len(p);y=sum(b for _,b in p)/len(p)
    if y<800 and x>1060: return 'fort'
    if y<1060: return 'northern-field'
    if x<700 and y<1470: return 'fountains'
    return 'brutus-field' if x>940 and y<1400 else 'dietmund-field'
n=[0]; F=[0]
def dd(p,z=False): return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in p)+(' Z' if z else '')
def dedupe(p):
    o=[]
    for q in p:
        if not o or o[-1]!=q:o.append(q)
    return o
def simp(p,t=1.0): return [tuple(map(int,q)) for q in LineString(p).simplify(t).coords]
used=set()
# trace points that make a step back where two traced lines meet
HOOK={(688,1454),(788,1568),(785,1570),(1138,912),(1266,1040),(1266,1360),(1390,1241),(1389,1233),(1121,1075),(1120,1076),(1168,1121),
 (1231,1634),(819,1288),(1457,1077),(1459,1077),(943,1613),(942,1616),(1070,758)}
def wall(p,id=None,cls='rm-s-wall',z=False,a=None,layer='walls'):
    if id is None: n[0]+=1; id=f'wall-{n[0]}'
    assert id not in used,id; used.add(id)
    groups[a or area(p)].append((1,f'<path id="{id}" class="{cls}" data-layer="{layer}" d="{dd(p,z)}"/>'))
def floor(p,layer,cls,a,holes=(),raw=None):
    F[0]+=1
    d=' '.join([dd(p,True)]+[dd(h,True) for h in holes])
    groups[a].append((0,f'<path id="floor-{F[0]}" class="{cls}" data-layer="{layer}" fill-rule="evenodd" d="{d}"/>'))
# --- cliff chains: (id, points); neighbours are joined at a shared point
def sl(i,a=0,b=None,rev=False):
    p=T[i][a:b]; return (i,p[::-1] if rev else p)
def ins(c,after,q):
    i,p=c; k=p.index(after); return (i,p[:k+1]+[q]+p[k+1:])
def chain(cs,closed=False,keep=()):
    cs=[(i,dedupe([q for q in p if q not in HOOK])) for i,p in cs]; full=[]
    for k,(i,p) in enumerate(cs):
        nx=cs[(k+1)%len(cs)][1][0] if (k+1<len(cs) or closed) else None
        if nx and nx!=p[-1]: p=p+[nx]
        # simplify between the points that other walls meet
        parts=[0]+[j for j in range(1,len(p)-1) if p[j] in keep]+[len(p)-1]
        q=[]
        for u,v in zip(parts,parts[1:]): q+=simp(p[u:v+1])[(1 if q else 0):]
        wall(q,'wall-'+i); full+=q[:-1] if (nx) else q
    return full
J={(1139,646),(1067,757),(1406,722),(1370,657),(1266,648),(1332,686),(1343,785),(1077,1733),(1101,1748),(1181,598),(1119,874),(1116,843),(1105,834),(1239,836),(1464,1119),(1513,1121),(1212,660)}
west=chain([
 ('te9f5a',[(1074,480),(1073,490),(1074,500),(1078,512),(1076,522),(1074,532),(1078,543),(1076,553)]+T['te9f5a']+[(1139,646)]),
 ins(sl('t27bbe'),(1070,758),(1067,757)) , sl('t276a3'),
 ('t40772',T['t40772'][1:18][::-1]+[(789,777)])],keep=J)
w2=chain([('ta92bd',[(778,784)]+T['ta92bd'][2:]),sl('t7ea8f'),sl('ta2b0f'),sl('t55be4')],keep=J)
wall([(552,1141),(549,1148),(540,1157),(533,1158)],cls='rm-s-wall_built',a='fountains')
w3=chain([sl('t9ca9f'),sl('tf53e4',0,2),sl('t60af0',1),('teb44d',T['teb44d'][2:][::-1]+[(501,1444)])],keep=J)
w4=chain([('t67726',[(506,1457)]+T['t67726'][3:-1]),sl('teff82',1),sl('tc9b68'),sl('ta9935'),sl('t8dbf6'),sl('t32f73',0,-1),sl('t4530f'),('ta18f2',[p for p in T['ta18f2'][:-2]]+[(784,1608)]),
 ('t4adac',T['t4adac'][1:6]+[(817,1673),(812,1681)])],keep=J)
w5=chain([('t4adacx2',[(825,1681)]+T['t4adac'][9:-1]),sl('tae43c',1,-1),('t13b8d',T['t13b8d']+[(1077,1733)]),('t055fd',T['t055fd'][:9][::-1])],keep=J)
e1=chain([('t7ffc3',T['t7ffc3']),('t95f8f',T['t95f8f'][:2]+[(1166,1735)]),sl('tf18b7',3),sl('tbf06a'),sl('ta3811'),sl('t85eea',0,-1),('t1d28b',T['t1d28b'][:-2][::-1]),
 sl('t40832',0,-1),sl('t921a3',0,-1),sl('t10c5e'),sl('t6cd4b'),sl('t60532'),('te6e1b',T['te6e1b'][1:][::-1]+[(1343,785)]),
 ('t38688',[p for p in T['t38688'][:12]]+[(1406,722)]+T['t38688'][12:]+[(1432,686),(1440,682),(1449,688),(1458,690),(1465,682),(1475,682),(1483,675),(1490,662),(1500,652),(1506,641)])],keep=J)
e2=chain([('tff09f',[(1504,612),(1494,610),(1488,618),(1480,626),(1472,629),(1463,621),(1454,625),(1440,635),(1430,643),(1424,651),(1414,657)]+T['tff09f']+[(1370,657)]),sl('te4931'),sl('t5ee63')],keep=J)
e3=chain([sl('td6d6e'),('taec01',[(1270,641),(1266,648),(1262,654),(1253,660),(1247,661),(1213,661)]),('t3b1fc',T['t3b1fc'][:5][::-1]),sl('t837e8'),
 ('tae1c0',T['tae1c0'][:-1]+[(1100,556),(1098,543),(1101,532),(1105,524),(1098,515),(1100,498),(1097,488),(1096,480)])],keep=J)
i1=chain([sl('t0a0d9')],True) if 0 else simp(T['t0a0d9']+[T['t0a0d9'][0]]); wall(i1[:-1],'wall-t0a0d9',z=True)
i2=chain([sl('t8fee8'),('t123f6',T['t123f6'][:-2][::-1]),sl('t7b4df',0,2)],True,J)
i3=chain([sl('t6c6e5'),sl('t65dab'),sl('t894d7',1,-1),sl('t12e12')],True)
i4=chain([sl('td4f3e'),sl('t7dfa7'),sl('td566e'),('t78737',T['t78737']),sl('taa92e'),('tded46',T['tded46'][1:-2][::-1]),('td07ac',T['td07ac'][:-1][::-1]),sl('t8f25b'),sl('t81ace'),
 sl('t6d793',2),('tbb44d',T['tbb44d'][::-1]),sl('t7b5f1'),sl('t0430a')],True,J)
def upto(p,q): return p[:p.index(q)+1]
def frm(p,q): return p[p.index(q):]
ponds=[simp(T[k]+[T[k][0]],1.2)[:-1] for k in ('tab3d3','t3997c','te85c9','t49b2c')]
W0=[p for p in west]; A=(1078,566)
outer=frm(W0,A)+w2+[(552,1141),(549,1148),(540,1157)]+w3+w4+w5+e1
cutE=(1425,687); cutN=(1409,662)
outer=upto(outer,cutE)+frm(e2,cutN)+[(1440,512)]+upto(e3,(1100,556))
outer=dedupe(outer)
P=Polygon(outer); print('outer valid',P.is_valid,P.area)
for nme,h in zip('i1 i2 i3 i4 p p p p'.split(),[i1,i2,i3,i4]+ponds): print(nme,Polygon(h).is_valid,P.contains(Polygon(h)))
floor(outer,'floor-L0','rm-f-floor_field','northern-field',[i1[:-1],i2,i3,i4]+ponds)
# --- ways past the exits
bat=dedupe([(1100,556)]+frm(e3,(1100,556))[1:]+[(1091,480),(1091,334),(1083,334),(1083,480)]+upto(W0,A))
floor(bat,'context','rm-f-floor_field','exits')
sau=dedupe(frm(e1,cutE)+[(1505,637),(1791,501),(1788,494),(1502,628)]+upto(e2,cutN))
floor(sau,'context','rm-f-floor_field','exits')
floor([(1414,512),(1422,512),(1523,356),(1515,352)],'context','rm-f-floor_built','exits')
floor([(1030,1780),(1010,1781),(990,1782),(990,1820),(1000,1818),(1012,1808),(1029,1802)],'context','rm-f-floor_field','exits')
floor([(778,784),(789,777),(771,746),(760,753)],'context','rm-f-floor_field','exits')
floor([(501,1444),(506,1457),(464,1457),(464,1444)],'context','rm-f-floor_field','exits')
floor([(812,1681),(825,1681),(820,1718),(807,1718)],'context','rm-f-floor_field','exits')
# --- fort and gate walls
B='rm-s-wall_built'
def b(id,*p,a='fort'): wall(list(p),id and 'wall-'+id,B,a=a)
b('t29109',(1181,598),(1163,615)); b('t50214',(1157,622),(1139,646))
b('t65731',(1370,657),(1386,683)); b('tb757b',(1390,691),(1406,722))
b('t721c4',(1067,757),(1082,783)); b('t3e302',(1088,794),(1105,834))
b('t72f8e',(1116,843),(1120,850),(1120,859)); b(None,(1120,869),(1119,874))
b('t08199',(1239,836),(1253,844),(1297,829)); b('t248d9',(1307,824),(1331,815),(1343,785))
b('tfa748',(1464,1119),(1483,1120),a='brutus-field'); b('t70eee',(1493,1120),(1513,1121),a='brutus-field')
b('t9033f',(1077,1733),(1083,1739),a='dietmund-field') if 0 else b('t9033f',(1077,1733),(1083,1739),a='dietmund-field')
b('t297ea',(1092,1745),(1101,1748),a='dietmund-field')
b('ta3a6a',(1266,648),(1277,682),(1281,684)); b('tf1d3a',(1287,688),(1291,690),(1332,686))
b('t60686',(1186,723),(1205,735)); b('t9e7ea',(1221,800),(1239,792)); b('tacce6',(1259,811),(1277,803)); b('t47181',(1303,796),(1322,788))
wall([(1318,870),(1338,870),(1338,890),(1318,890)],'wall-t2417e',B,z=True,a='fort')
south=[(1219,660),(1226,688),(1233,692),(1240,690),(1258,701),(1302,727),(1305,733),(1327,746)]
north=[(1225,660),(1230,686),(1234,688),(1240,686),(1249,691),(1254,684),(1270,694),(1267,703),(1276,709),(1280,704),(1299,712),(1295,719),(1303,724),(1307,730),(1326,740)]
floor(south+north[::-1],'floor-L1','rm-f-floor_built','fort')
b('teeefb',*south[:5],(1266,706)); b('td4f3f',(1274,710),*south[5:])
b('t44627',*north[:5]); b(None,(1254,684),(1270,694),(1267,703)); b(None,(1276,709),(1280,704),(1299,712)); b('t843d9',*north[11:])
# --- siege platforms: laid floor, a low wall on three sides
plats={k:T[k] for k in 'tf691c t70917 tbae0e t50f59 t6c490 t91ee3 t68958 te0e8f te0727 td7725 t8ec94 t388d5 t36397'.split()}
plats['tf691c']=[(1023,1126),(1017,1132),(1014,1132),(1012,1131),(1012,1127),(1018,1120)]
plats['+']=[(x-32,y) for x,y in T['t91ee3']]
for k,p in plats.items():
    a=area(p); floor(p,'floor-L0','rm-f-floor_built',a); wall(p,None if k=='+' else 'wall-'+k,B,a=a)
# --- field walls beside the road
for k in 't59286 tc36e2 t275f3 t290f6 tbe288 tebb9a tc7e15 tc50e6 t1bd21 t1f391 t53348 tb84c0 t71e96 tef3f7 t82e2c t55ad7 taae10 t0b8cf t985f0 tda2be t3dd42 t3dff6 t48fd6 t73c68 t9c6c5 t275fd tda71b t82051 t78cff t8bd7e t06d4f t6bfbb t8717e td657f t36049 t8b224 t5a34f t368cd t31c7b t57462 tabbe9 tdc0eb t63fd0 td8a24 ta1573 t4d7d7'.split():
    p=T[k]; m=max(((u,v) for u in p for v in p),key=lambda q:(q[0][0]-q[1][0])**2+(q[0][1]-q[1][1])**2)
    u,v=m
    if k=='t57462': u,v=(998,1548),(1009,1533)
    if k=='tabbe9': u,v=(1016,1535),(1031,1545)
    if abs(u[0]-v[0])<=1: v=(u[0],v[1])
    if abs(u[1]-v[1])<=1: v=(v[0],u[1])
    wall([u,v],'wall-'+k,B)
wall([(964,1468),(982,1468)],None,B)
for k,w in enumerate([((839,1062),(846,1077)),((982,825),(995,814)),((969,1228),(979,1239)),((1002,1478),(1011,1493)),((1042,1552),(1056,1561)),((858,1351),(869,1363))],20): wall(list(w),f'wall-{k}',B)
# --- ledges
def L(id,*p): 
    if id is None: n[0]+=1
    wall(list(p),f'ledge-{id or n[0]}')
L('t20cd0',(776,966),(784,984),(787,1000),(799,1005),(812,1012),(817,1026),(819,1040))
L('t09414',(720,1057),(721,1087),(730,1102),(743,1104),(752,1118),(752,1143))
L(None,(656,1088),(664,1099),(676,1104),(687,1112),(689,1127),(691,1142))
L(None,(815,1133),(842,1137),(857,1133),(875,1139),(880,1150),(882,1183))
L('t4e061',(944,1084),(942,1096),(945,1111),(949,1132),(967,1135),(993,1137),(1007,1145),(1006,1177),(1013,1194),(1033,1203),(1042,1223),(1062,1233),(1071,1243),(1074,1257),(1087,1265),(1099,1270),(1104,1282),(1103,1302))
L(None,(1102,1327),(1105,1354),(1126,1362),(1137,1375))
L('td4b89',(1063,1135),(1088,1137),(1102,1145),(1104,1160),(1102,1183),(1105,1222),(1127,1234),(1143,1231),(1158,1233),(1167,1247),(1163,1258),(1148,1265))
L('t92a6a',(1156,1104),(1147,1104),(1141,1108),(1136,1130),(1135,1155),(1143,1165),(1157,1170),(1167,1178),(1169,1190),(1180,1200),(1193,1204),(1200,1213),(1201,1240),(1198,1262),(1198,1297))
L(None,(1139,1268),(1135,1287),(1137,1323),(1155,1328),(1167,1339),(1167,1360))
L(None,(1232,1185),(1230,1203),(1233,1224),(1244,1230),(1260,1234))
L(None,(1040,1326),(1013,1329),(1008,1347),(997,1360),(980,1363),(975,1377),(976,1407),(981,1419),(997,1426),(1015,1423),(1040,1427))
L('tce2fb',(720,1407),(728,1422),(748,1429),(753,1447),(767,1456),(787,1456),(807,1457),(815,1470),(825,1485),(842,1491),(849,1507),(847,1528))
L('t75577',(911,1417),(914,1440),(911,1457),(913,1477),(927,1487),(952,1488))
L('t2af5d',(868,1555),(883,1550),(897,1552),(908,1558),(912,1573),(911,1597))
L('t996f1',(1136,1503),(1138,1512),(1135,1523),(1135,1539),(1138,1561))
L(None,(1166,1582),(1169,1608),(1189,1617),(1199,1627),(1198,1638),(1202,1653),(1200,1666))
L('tf6445',(576,1297),(589,1302),(595,1314),(611,1328))
L(None,(784,1377),(783,1405),(790,1420),(800,1424),(818,1422))
L(None,(882,1455),(879,1493),(883,1511),(892,1519),(917,1521),(935,1521),(945,1540),(963,1552),(971,1556),(976,1571))
L(None,(789,1240),(784,1245),(784,1253),(782,1259),(785,1266),(787,1273),(784,1280),(785,1287),(787,1294))
# --- pale ridges
def R(id,*p): wall(list(p),'ledge-'+id,z=True)
R('t23e6c',(1351,793),(1357,798),(1361,806),(1362,812),(1359,820),(1354,812),(1349,803),(1349,798))
L('tc7116',(1359,820),(1359,831),(1361,840),(1365,849),(1367,855))
R('t745fe',(1367,855),(1374,861),(1378,869),(1378,875),(1376,880),(1370,875),(1366,867),(1366,861))
L('tf4a20',(1418,946),(1425,952),(1431,961),(1435,971))
R('t7832a',(1480,1072),(1470,1083),(1467,1096),(1472,1107),(1477,1097))
R('tebb09',(1384,1291),(1379,1296),(1374,1306),(1363,1315),(1357,1328),(1346,1343),(1346,1351),(1350,1350),(1357,1342),(1366,1330),(1371,1318),(1383,1305),(1388,1293))
s=re.sub(r'<g id=.*</g>\n','',open('drawing.svg').read(),flags=re.S)
body=''
for k,v in groups.items():
    v.sort(key=lambda t:t[0]); body+=f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(x for _,x in v)+'\n</g>\n'
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))

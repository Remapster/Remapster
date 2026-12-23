import re
B={}
def add(a,i,layer,cls,geo):
    B.setdefault(a,[]).append(f'<{geo.split(" ",1)[0]} id="{i}" data-layer="{layer}" class="{cls}" {geo.split(" ",1)[1]}/>')
def p(a,i,l,c,d): add(a,i,l,c,f'path d="{d}"')
def r(x0,y0,x1,y1): return f'M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z'
LM,DC,W='landmarks','decorations','water'
OUT='rm-s-building'; GOLD='rm-f-building'; DEC='rm-s-decoration'; DET='rm-s-detail'
# water
p('town-edge','water.sea-north',W,'rm-f-water_city','M544,986 L710,986 L710,911 L698,911 L698,783 L710,783 L710,732 L826,617 L928,617 L928,605 L957,605 L957,542 L975,498 L994,449 L840,490 L720,560 L600,690 L544,810 Z')
p('town-edge','water.sea-south',W,'rm-f-water_city','M544,1117 L710,1117 L710,1372 L826,1487 L864,1487 L864,1499 L944,1499 L940,1532 L946,1564 L945,1590 L840,1580 L740,1530 L620,1430 L544,1310 Z')
n=0
for a,bx in [('west-town',[(880,988,908,1000),(922,988,976,1000),(880,1104,908,1115),(922,1104,950,1115)]),
 ('castle-ramp',[(1160,872,1190,884),(1204,872,1232,884)]),
 ('coronal-esplanade',[(1250,1142,1278,1154),(1294,1142,1322,1154),(1352,1142,1382,1154),(1396,1142,1424,1154),(1235,1232,1278,1242),(1294,1232,1322,1242),(1352,1232,1382,1242),(1396,1232,1424,1242)])]:
    for b in bx:
        n+=1; p(a,f'water.channel-{n}',W,'rm-f-water_city',r(*b))
# gold buildings
p('room-589','peacekeepers',LM,GOLD,r(746,909,845,976))
p('room-589','peacekeepers-lines',LM,OUT,'M845,944 L845,909 L746,909 L746,976 L845,976 L845,972 M746,944 L756,944 M768,944 L845,944')
p('room-590','scouts-lines',LM,OUT,'M845,1162 L845,1127 L746,1127 L746,1194 L845,1194 L845,1190 M746,1162 L756,1162 M768,1162 L845,1162')
p('room-590','scouts',LM,GOLD,r(746,1127,845,1194))
add('west-town','library',LM,OUT+' '+GOLD,'circle cx="784" cy="1293" r="59"')
p('west-town','auction-house',LM,OUT+' '+GOLD,r(1056,1270,1074,1372))
# towers
for i,sq,c in [('tower-square',r(1067,1017,1149,1088),(1108,1052)),('tower-east',r(1447,646,1523,722),(1485,685)),
  ('tower-south',r(1232,1555,1303,1638),(1267,1597)),('tower-bend','M1141,1481 L1176,1542 L1111,1586 L1074,1524 Z',(1125,1534)),
  ('tower-north',None,(1170,523)),('tower-north-east',None,(1549,541))]:
    if i=='tower-square':
        p('aqueduct','tower-square-fill',LM,'rm-f-paper','M1067,1017 L1149,1017 L1149,1037 L1120,1037 L1113,1041 L1109,1048 L1109,1056 L1113,1063 L1120,1067 L1149,1067 L1149,1088 L1067,1088 Z')
        p('aqueduct',i,LM,OUT,'M1149,1037 L1149,1017 L1067,1017 L1067,1088 L1149,1088 L1149,1067')
        p('aqueduct','tower-square-arch',LM,'rm-s-trail','M1149,1037 L1149,1067')
    elif sq: p('aqueduct',i,LM,OUT+' rm-f-paper',sq)
    add('aqueduct',i+'-dome',LM,OUT,f'circle cx="{c[0]}" cy="{c[1]}" r="29"')
# bridge posts, shaft, gate
p('big-bridge','bridge-post-n',LM,OUT+' rm-f-paper',r(598,981,614,997)); p('big-bridge','bridge-post-s',LM,OUT+' rm-f-paper',r(598,1106,614,1122))
p('west-town','shaft',LM,OUT,r(1039,1035,1064,1068))
p('coronal-esplanade','castle-gate',LM,OUT,'M1445,1166 L1445,1218')
p('coronal-esplanade','castle-gate-n',LM,OUT+' rm-f-paper',r(1437,1148,1453,1166)); p('coronal-esplanade','castle-gate-s',LM,OUT+' rm-f-paper',r(1437,1218,1453,1236))
p('coronal-esplanade','ramp-terrace',DC,DET,'M1578,988 L1632,988 L1632,1115 L1578,1115')
# gardens
g=DEC
p('west-town','lawn-n',DC,g,r(742,983,846,1007)); p('west-town','lawn-s',DC,g,r(742,1096,846,1121))
p('west-town','green',DC,g,'M884,1028 L978,1028 L978,1076 L884,1076 L874,1066 L874,1038 Z')
add('west-town','statue',LM,OUT,'circle cx="962" cy="1052" r="8"')
p('west-town','garden-n',DC,g,'M880,962 L880,988 M908,962 L908,988 M922,974 L922,988 M976,974 L976,988')
p('west-town','garden-s',DC,g,'M880,1115 L880,1137 M908,1115 L908,1129 M922,1115 L922,1129 M950,1115 L950,1136')
for k,(x0,x1) in enumerate([(1250,1278),(1294,1322),(1352,1382),(1396,1424)]): p('coronal-esplanade',f'garden-esp-n{k+1}',DC,g,f'M{x0},1142 L{x0},1116 M{x1},1116 L{x1},1142')
for k,(x0,x1) in enumerate([(1235,1278),(1294,1322),(1352,1382),(1396,1424)]):
    p('coronal-esplanade',f'garden-esp-s{k+1}',DC,g,(f'M{x0},1242 L{x0},1282 ' if k else '')+f'M{x1},1242 L{x1},1282')
p('coronal-esplanade','planter-court',DC,g,'M1330,1346 L1346,1346 L1357,1357 L1357,1373 L1346,1384 L1330,1384 L1319,1373 L1319,1357 Z')
# roof lines of the houses, as on the game map
p('town-edge','houses-north',DC,DET,'M739,704 L860,704 M736,707 L736,783 M829,704 L829,746 M928,694 L860,694 L860,725 L928,725 M979,694 L996,694 L996,732 M954,732 L1074,732 M1045,821 L1074,821 M800,809 L800,884')
p('town-edge','houses-cafe',DC,DET,'M880,936 L952,936 L952,974 M915,912 L915,936 M1074,945 L1043,945 L1043,1026 M1043,1000 L1074,1000 M1030,1026 L1067,1026')
p('town-edge','houses-south',DC,DET,'M877,1217 L954,1217 M954,1206 L954,1270 M1031,1205 L1031,1270 M852,1297 L852,1376 L915,1376 M790,1356 L852,1356 M790,1356 L790,1452 M864,1376 L864,1487 M966,1373 L992,1373 L992,1499')
p('town-edge','houses-esplanade',DC,DET,'M1248,931 L1274,931 L1274,962 M1248,962 L1311,962 M1288,895 L1325,895 L1325,923 L1350,923 L1350,895 L1392,895 L1392,960 M1364,960 L1440,960 L1440,1116 M1248,1053 L1318,1053 M1318,1024 L1274,1024 L1274,1053 M1350,1053 L1440,1053')
p('town-edge','houses-south-east',DC,DET,'M1197,1245 L1235,1245 M1278,1282 L1278,1336 L1312,1336 M1398,1282 L1398,1336 M1440,1282 L1440,1336 L1363,1336 M1376,1347 L1376,1336 M1197,1400 L1299,1400 M1318,1410 L1318,1500 M1361,1410 L1361,1500 M1376,1398 L1376,1449')
B['room-590'].reverse()
s=open('scratch/base-decor.svg').read()
for a,els in B.items():
    s=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(els)+'\n',s); 
open('out/decor.svg','w').write(s)

import re
base=open('scratch/base.svg').read()
G={}
def add(a,s): G.setdefault(a,[]).append(s)
def smooth(p):
    o=''
    n=len(p)
    for i in range(n-1):
        a=p[max(i-1,0)];b=p[i];c=p[i+1];d=p[min(i+2,n-1)]
        o+=' C%d %d %d %d %d %d'%(round(b[0]+(c[0]-a[0])/6),round(b[1]+(c[1]-a[1])/6),round(c[0]-(d[0]-b[0])/6),round(c[1]-(d[1]-b[1])/6),c[0],c[1])
    return o
def L(p): return ''.join(' L%d %d'%q for q in p)
# coasts, from the sea walls outward to the edge of the map
NW=[(896,621),(898,592),(880,568),(820,560),(740,564),(660,556),(618,528),(598,480),(566,448),(526,418),(536,380),(560,350),(536,312),(558,240),(538,200),(500,160),(452,138),(412,122),(396,92),(344,92),(318,40),(306,0)]
NE=[(1331,621),(1400,630),(1490,634),(1590,646),(1672,642),(1694,618),(1642,574),(1672,518),(1706,446),(1690,380),(1692,310),(1676,254),(1690,200),(1698,140),(1716,126),(1776,186),(1824,222),(1890,226),(1938,176),(1944,104),(1914,60),(1948,0)]
SW=[(845,1555),(780,1562),(700,1556),(630,1562),(556,1552),(532,1586),(582,1632),(562,1680),(582,1730),(552,1784),(520,1830),(472,1846),(420,1860),(404,1926),(364,1972),(358,2010),(368,2048)]
SE=[(1280,1555),(1282,1588),(1306,1612),(1400,1620),(1500,1614),(1610,1628),(1720,1622),(1776,1614),(1802,1642),(1866,1658),(1950,1640),(1996,1616),(2026,1650),(2048,1676)]
SE2=[(2048,1782),(1996,1822),(1938,1818),(1884,1888),(1830,1938),(1814,1996),(1838,2048)]
def coast(a,i,p): add(a,f'<path id="{i}" class="rm-s-decoration" data-layer="decorations" data-unreached="1" d="M{p[0][0]} {p[0][1]}{smooth(p)}"/>')
N='M306 0 L1948 0'+smooth(NE[::-1])+L([(1299,621),(1299,647),(1184,647),(1184,691),(1101,691),(1075,716),(1075,755),(1024,755),(1024,691),(1011,691),(1011,680),(992,680),(992,647),(928,647),(928,621),(896,621)])+smooth(NW)+' Z'
S='M1838 2048 L368 2048'+smooth(SW[::-1])+L([(877,1555),(877,1529),(992,1529),(992,1496),(1011,1496),(1011,1485),(1075,1485),(1101,1460),(1101,1421),(1152,1421),(1152,1485),(1165,1485),(1165,1496),(1184,1496),(1184,1529),(1248,1529),(1248,1555),(1280,1555)])+smooth(SE)+L([SE2[0]])+smooth(SE2)+' Z'
add('sea-walls',f'<path id="water.north" class="rm-f-water" data-layer="water" d="{N}"/>')
add('sea-walls',f'<path id="water.south" class="rm-f-water" data-layer="water" d="{S}"/>')
for i,p in(('coast.north-west',NW),('coast.north-east',NE),('coast.south-west',SW),('coast.south-east',SE),('coast.far-south-east',SE2)): coast('sea-walls',i,p)
def rect(a,i,x0,y0,x1,y1,c,lay='landmarks'): add(a,f'<path id="{i}" class="{c}" data-layer="{lay}" d="M{x0} {y0} L{x1} {y0} L{x1} {y1} L{x0} {y1} Z"/>')
def ln(a,i,d,c='rm-s-building',lay='landmarks'): add(a,f'<path id="{i}" class="{c}" data-layer="{lay}" d="{d}"/>')
gold='rm-f-building rm-s-building'; pap='rm-f-paper rm-s-building'
def goldb(a,i,b,inner=None,line=None):
    rect(a,i,*b,gold)
    if inner: rect(a,i+'-top',*inner,'rm-s-building')
    if line: ln(a,i+'-top',line)
goldb('philosophers-alley','house.west',(788,819,820,857),line='M788 845 L798 845 L798 857')
goldb('philosophers-alley','house.east',(845,807,877,844),(855,819,867,831))
goldb('stoneserpent-square','house.stoneserpent',(846,1319,877,1356),(855,1332,867,1344))
goldb('gladiators-alley','house.north',(1319,1299,1357,1331),line='M1319 1321 L1329 1321 L1329 1331')
goldb('gladiators-alley','house.south',(1332,1357,1369,1389),(1344,1367,1356,1379))
goldb('north-port','office.north',(1101,752,1139,784),(1114,762,1126,774))
goldb('south-port','office.south',(1037,1392,1075,1424),(1050,1402,1062,1414))
goldb('north-port','hall.north',(1146,889,1219,958),(1146,889,1190,930)); rect('north-port','hall.north-roof',1164,904,1178,918,'rm-s-building')
goldb('south-port','hall.south',(1146,1213,1214,1287),(1180,1246,1214,1287)); rect('south-port','hall.south-roof',1190,1257,1204,1271,'rm-s-building')
# fountain
a='serpentking-square'
rect(a,'fountain',1058,1058,1118,1118,pap)
rect(a,'fountain-basin',1067,1067,1109,1109,'rm-f-pond rm-s-building')
ln(a,'fountain-arms','M1088 1067 L1088 1077 M1088 1099 L1088 1109 M1067 1088 L1077 1088 M1099 1088 L1109 1088')
ln(a,'fountain-foot','M1088 1077 L1099 1088 L1088 1099 L1077 1088 Z',pap)
add(a,f'<circle id="fountain-urn" class="{pap}" data-layer="landmarks" cx="1088" cy="1088" r="4"/>')
# stalls
for n,(x,y) in enumerate([(720,1037),(777,1037),(720,1136),(777,1136)],1): rect('balrahn-way',f'stall.balrahn-{n}',x-8,y-6,x+8,y+6,pap)
rect('north-port','stall.north',1053,822,1071,834,pap); rect('south-port','stall.south',1083,1270,1101,1283,pap)
# rails with their gates, and the posts of the sign arches
for p,i,d in(('north-port','rail.north-west','M1077 752 L1084 752 M1093 752 L1100 752'),('north-port','rail.north-east','M1140 783 L1147 783 M1156 783 L1163 783'),('south-port','rail.south-west','M1013 1392 L1020 1392 M1029 1392 L1036 1392'),('south-port','rail.south-east','M1076 1423 L1083 1423 M1092 1423 L1099 1423')): ln(p,i,d,'rm-s-detail','decorations')
for p,i,x,y in(('north-port','a',1080,784),('north-port','b',1097,784),('north-port','c',1143,752),('north-port','d',1161,752),('south-port','e',1015,1424),('south-port','f',1033,1424),('south-port','g',1079,1392),('south-port','h',1096,1392)): add(p,f'<circle id="post.{i}" class="rm-f-ink_deco" data-layer="decorations" cx="{x}" cy="{y}" r="2"/>')
# rooms
add('room-562','<circle id="temple-ring" class="rm-f-paper rm-s-decoration" data-layer="decorations" cx="1344" cy="954" r="16"/>')
rect('room-560','chamber-plinth',1468,862,1505,903,'rm-f-paper rm-s-decoration','decorations')
rect('room-560','chamber-plinth-top',1476,870,1497,895,'rm-s-decoration','decorations')
ln('way-of-the-devout','gate.east','M1590 1062 L1590 1113')
D0='way-of-the-devout'
rect(D0,'front.temple',1328,975,1360,1008,gold)
rect(D0,'front.chamber',1433,978,1466,1008,gold); ln(D0,'front.chamber-lines','M1440 978 L1440 1008 M1453 978 L1453 1008')
rect(D0,'front.agency',1430,1168,1466,1195,gold); ln(D0,'front.agency-lines','M1441 1168 L1441 1195 M1453 1168 L1453 1195')
# stairs: x = treads across a climb along x
def st(area,i,ax,x0,x1,y0,y1):
    d='';a,b=(x0,x1) if ax=='x' else (y0,y1)
    n=round((b-a)/5)
    for k in range(n+1):
        t=round(a+(b-a)*k/n)
        d+=(f'M{t} {y0} L{t} {y1} ' if ax=='x' else f'M{x0} {t} L{x1} {t} ')
    ln(area,'stairs.'+i,d.strip(),'rm-s-stair','stairs')
P,S1,Q,B,D,N1,S2='philosophers-alley','stoneserpent-square','serpentking-square','balrahn-way','way-of-the-devout','north-port','south-port'
A='gladiators-alley'
for z in [(P,'philosopher-1','x',761,798,755,774),(P,'philosopher-2','x',866,903,890,909),(S1,'stoneserpent-1','x',761,798,1267,1286),(N1,'north-port-1','x',1017,1055,890,909),(S2,'south-port-1','x',1017,1055,1267,1286),(B,'balrahn-1','x',866,903,1011,1030),(B,'balrahn-2','x',866,903,1146,1165),(D,'devout-1','x',1274,1311,1146,1165),(A,'gladiator-1','x',1306,1343,1287,1299),(A,'gladiator-2','x',1344,1382,1389,1401),(N1,'low-way-north','x',952,983,899,918),(S2,'low-way-south','x',952,983,1258,1277),(P,'philosopher-3','y',775,788,829,868),(P,'philosopher-4','y',877,890,794,833),(S1,'stoneserpent-2','y',877,890,1306,1344),(Q,'serpentking-1','y',1011,1030,1018,1056),(Q,'serpentking-2','y',1146,1165,1120,1158),(A,'gladiator-3','y',1402,1421,1273,1311),(A,'gladiator-4','y',1267,1286,1378,1415)]: st(*z)
ln(B,'step.west-gate','M609 1076 L619 1076 L619 1101 L609 1101','rm-s-stair','stairs')
ln(D,'step.east-gate','M1580 1076 L1570 1076 L1570 1101 L1580 1101','rm-s-stair','stairs')
ln(D,'step.temple','M1325 1024 L1363 1024','rm-s-stair','stairs'); ln(D,'step.chamber','M1427 1024 L1466 1024','rm-s-stair','stairs'); ln(D,'step.agency','M1427 1152 L1466 1152','rm-s-stair','stairs')
out=base
for k,v in G.items():
    out,n=re.subn(r'(<g id="%s"[^>]*>\n)'%re.escape(k),lambda m:m.group(1)+'\n'.join(v)+'\n',out); assert n==1,k
open('out/decor.svg','w').write(out)

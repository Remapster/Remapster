import re,sys
A='out/decor.svg'
s=open(A).read()
s=re.sub(r'(<g id="[^"]+" data-name="[^"]+">\n).*?(</g>)',r'\1\2',s,flags=re.S)
G={}
def add(a,x): G.setdefault(a,[]).append(x)
def P(a,i,l,c,d): add(a,f'<path id="{i}" data-layer="{l}" class="{c}" d="{d}"/>')
def C(a,i,l,c,x,y,r): add(a,f'<circle id="{i}" data-layer="{l}" class="{c}" cx="{x}" cy="{y}" r="{r}"/>')
def R(a,i,l,c,x,y,w,h): add(a,f'<rect id="{i}" data-layer="{l}" class="{c}" x="{x}" y="{y}" width="{w}" height="{h}"/>')
W,L,D='water','landmarks','decorations'
B='rm-f-building'; O='rm-s-building'; BO='rm-f-building rm-s-building'; DE='rm-s-decoration'
P('dhalmel-farm','water.lake',W,'rm-f-pond','M978,737 L981,724 L986,719 L994,716 L1004,714 L1012,717 L1020,723 L1027,738 L1033,759 L1045,773 L1050,794 L1045,819 L1046,842 L1040,857 L1010,868 L994,882 L992,896 L992,912 L1000,924 L1012,934 L1018,952 L1017,976 L1016,995 L1017,1009 L1012,1012 L999,1016 L987,1014 L980,1010 L978,995 L979,976 L976,950 L970,933 L957,916 L955,897 L955,873 L960,853 L973,838 L990,827 L1002,813 L1005,794 L998,776 L986,759 Z')
P('bomingo-round','water.canal',W,'rm-f-pond','M974,1294 L974,1273 L979,1269 L992,1269 L997,1273 L997,1294 Z M974,1318 L974,1310 L997,1310 L997,1327 L986,1321 Z M948,1386 L948,1412 L972,1412 L972,1394 L960,1391 Z')
b='bomingo-round'
C(b,'fountain.ring',L,DE,972,1356,38)
C(b,'fountain.basin',L,'rm-f-pond',972,1356,18)
C(b,'fountain.rim',L,O,972,1356,18)
C(b,'tent.east',L,BO,1079,1332,12)
C(b,'tent.south',L,BO,1006,1434,12)
P(b,'terrace.outer-nw',D,DE,'M935,1280 L908,1280 L858,1330 L840,1337')
P(b,'terrace.outer-w',D,DE,'M838,1344 L870,1344 L870,1372 L910,1412')
P(b,'terrace.inner-w',D,DE,'M948,1292 L910,1292 L880,1322 L880,1368 L925,1413')
P(b,'terrace.outer-e',D,DE,'M1033,1286 L1070,1323')
P(b,'terrace.inner-e',D,DE,'M1025,1293 L1044,1320 L1066,1366')
P(b,'planks.canal',D,DE,'M974,1294 L974,1310 M997,1294 L997,1310 M948,1412 L948,1430 M972,1412 L972,1430')
P('east-road','arch.east',D,'rm-s-trail','M1070,1417 L1037,1452 M1097,1446 L1083,1474')
P('boneworkers-yard','arch.south',D,'rm-s-trail','M858,1627 L891,1627 M884,1671 L904,1654')
P('consulate','consulate.fill',L,B,'M853,1216 L835,1216 L781,1270 L781,1289 L785,1299 L796,1307 L806,1321 L822,1327 L834,1312 L836,1294 L843,1286 L849,1280 L858,1270 L873,1270 L887,1256 Z')
P('consulate','consulate.roof',L,O,'M823,1235 L842,1254 L842,1258 L817,1282 L793,1258')
P('consulate','consulate.porch',D,DE,'M836,1312 L850,1311 L864,1302 L873,1288 L876,1272')
m='manustery'
P(m,'manustery.fill',L,B,'M951,1117 L954,1104 L960,1097 L970,1091 L982,1089 L1035,1089 L1049,1092 L1060,1100 L1066,1110 L1067,1116 L1065,1127 L1060,1136 L1051,1142 L1040,1144 L1003,1144 L1003,1190 L1028,1190 L1029,1198 L1040,1198 L1051,1200 L1060,1206 L1066,1217 L1068,1226 L1066,1236 L1060,1245 L1051,1251 L1037,1252 L1033,1252 L1033,1262 L995,1262 L995,1252 L976,1252 L965,1250 L956,1244 L951,1236 L951,1215 L956,1206 L965,1200 L976,1198 L987,1198 L987,1144 L976,1144 L965,1142 L956,1136 L951,1127 Z')
C(m,'manustery.dome',L,O,1020,1116,23)
def shop(a,i,d,porch):
    P(a,i+'.fill',L,B,d); P(a,i+'.porch',D,DE,porch)
shop('weavers-yard','weavers-w','M817,1536 L819,1527 L817,1517 L809,1510 L800,1508 L790,1510 L783,1517 L753,1570 L750,1579 L753,1589 L760,1596 L770,1599 L782,1593 L788,1586 Z','M807,1555 L818,1561 L806,1582 L795,1576')
P('weavers-yard','weavers-e.leader',D,'rm-s-leader','M902,1535 L796,1709.5 L684,1709.5')
shop('weavers-yard','weavers-e','M885,1535 L873,1557 L870,1566 L873,1576 L880,1583 L889,1585 L899,1583 L906,1576 L936,1523 L939,1513 L936,1504 L929,1497 L920,1494 L910,1497 L900,1508 Z','M893,1521 L882,1515 L870,1536 L881,1542')
shop('boneworkers-yard','boneworkers','M1024,1623 L1021,1632 L1014,1639 L1004,1642 L995,1639 L988,1632 L985,1623 L985,1562 L988,1552 L995,1545 L1004,1543 L1014,1545 L1021,1552 L1024,1562 Z','M1026,1580 L1039,1580 L1039,1604 L1026,1604')
shop('boneworkers-yard','goods','M1063,1632 L1066,1622 L1073,1615 L1083,1612 L1092,1615 L1099,1622 L1102,1632 L1102,1692 L1099,1702 L1092,1709 L1083,1712 L1073,1709 L1066,1702 L1063,1692 Z','M1061,1650 L1048,1650 L1048,1674 L1061,1674')
shop('stables','stables','M1448,1510 L1476,1510 L1476,1502 L1508,1502 L1515,1514 L1521,1524 L1522,1587 L1516,1611 L1449,1611 L1439,1609 L1432,1602 L1430,1592 L1430,1531 L1432,1522 L1439,1515 Z','M1428,1531 L1416,1531 L1416,1559 L1408,1559 L1408,1592 L1428,1592')
P('stables','stables.stalls',L,B,'M1449,1458 L1472,1459 L1508,1455 L1513,1460 L1508,1472 L1508,1502 L1476,1502 L1476,1510 L1449,1510 Z')
P('stables','stables.line',L,O,'M1449,1475 L1449,1510')
def grove(a,r,p,c):
    R(a,'longhouse.'+a[6:],L,BO,*r); P(a,'longhouse.'+a[6:]+'.porch',D,DE,p); C(a,'hut.'+a[6:],L,BO,*c,15)
grove('grove-nw',(1146,372,38,76),'M1153,450 L1153,458 L1178,458 L1178,450',(1236,434))
grove('grove-ne',(1345,506,76,38),'M1343,513 L1335,513 L1335,537 L1343,537',(1401,595))
grove('grove-se',(1345,762,76,38),'M1343,769 L1335,769 L1335,793 L1343,793',(1358,851))
grove('grove-s',(1248,960,38,76),'M1255,958 L1255,950 L1280,950 L1280,958',(1197,1018))
C('grove-walks','hut.farm',L,BO,1066,732,14)
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
dr=open(A.replace('out/decor','drawing')).read()
ws=[]
for m_ in re.finditer(r'<path [^>]*class="(rm-s-wall(?:_built)?)" data-layer="walls" d="([^"]+)"',dr):
    for sub in m_[2].split('M')[1:]:
        q=[tuple(map(float,t.split(','))) for t in re.findall(r'-?[\d.]+,-?[\d.]+',sub)]
        if 'Z' in sub: q.append(q[0])
        ws.append(LineString(q).buffer(2.1 if m_[1]=='rm-s-wall' else 1.6))
ws=unary_union(ws)
def trim(m_):
    q=[tuple(map(float,t.split(','))) for t in re.findall(r'-?[\d.]+,-?[\d.]+',m_[2])]
    g=Polygon(q).difference(ws)
    gs=[k for k in getattr(g,'geoms',[g]) if k.area>12]
    d=' '.join('M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in r.simplify(.2).coords[:-1])+' Z' for k in gs for r in [k.exterior,*k.interiors])
    return m_[1]+d+'"/>'
for a,x in G.items():
    x=[re.sub(r'^(<path [^>]*class="rm-f-building" d=")([^"]+)"/>',trim,l) for l in x]
    s,n=re.subn(rf'(<g id="{a}" data-name="[^"]+">\n)',lambda m:m.group(1)+'\n'.join(x)+'\n',s); assert n==1,a
open(A,'w').write(s)

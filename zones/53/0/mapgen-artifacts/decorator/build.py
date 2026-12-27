import re
G={k:[] for k in('north-half','ways','crossings','south-half','exits')}
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def curve(p,closed=False):
    # soft line through the midpoints
    mid=lambda a,b:(round((a[0]+b[0])/2),round((a[1]+b[1])/2))
    f=lambda q:'%d,%d'%q
    if closed:
        n=len(p); s='M'+f(mid(p[-1],p[0]))
        return s+''.join(' Q%s %s'%(f(p[i]),f(mid(p[i],p[(i+1)%n]))) for i in range(n))+' Z'
    s='M'+f(p[0])+' L'+f(mid(p[0],p[1]))
    return s+''.join(' Q%s %s'%(f(p[i]),f(mid(p[i],p[i+1]))) for i in range(1,len(p)-1))+' L'+f(p[-1])
def add(g,i,layer,cls,d,extra=''): G[g].append(f'<path id="{i}" class="{cls}" data-layer="{layer}"{extra} d="{d}"/>')
def rect(x0,y0,x1,y1): return f'M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z'
# water
west=P('768,1299 742,1286 712,1284 683,1292 667,1320 645,1339 643,1355 622,1383 571,1421 553,1452 537,1456 485,1441 458,1480 432,1499 423,1595 414,1618 440,1672 424,1695 434,1717 433,1739 406,1789 384,1791 360,1759 307,1730 257,1710 160,1718 64,1706 0,1712')
east=P('1203,1299 1236,1288 1290,1264 1336,1258 1365,1268 1369,1334 1378,1357 1352,1409 1368,1434 1358,1456 1359,1478 1393,1534 1408,1530 1418,1512 1460,1478 1485,1469 1497,1449 1574,1454 1599,1417 1646,1383 1667,1355 1692,1319 1707,1291 1710,1242 1760,1222 1840,1232 1940,1210 2048,1216')
shore='768,1299 800,1299 800,1274 864,1274 864,1242 883,1242 883,1229 896,1229 896,1165 947,1165 947,1203 973,1229 990,1229 990,1293 1007,1293 1007,1229 1037,1229 1037,1242 1056,1242 1056,1274 1171,1274 1171,1299 1203,1299'
isles={'south':'798,1733 828,1704 850,1680 895,1663 925,1636 964,1616 1010,1616 1046,1662 1084,1660 1098,1700 1116,1738 1116,1768 1096,1810 1068,1845 1032,1850 996,1840 960,1788 926,1800 900,1810 850,1788 815,1762',
'south-b':'834,1626 866,1614 885,1630 876,1648 860,1648','south-c':'914,1624 928,1618 930,1597 917,1591 904,1611',
'west-a':'676,1420 698,1418 705,1401 689,1378 646,1390','west-b':'622,1454 638,1450 630,1435 616,1441','west-c':'523,1566 557,1574 544,1530 528,1522 509,1544',
'west-d':'476,1684 518,1693 540,1683 549,1651 529,1623 500,1615 475,1633 465,1667',
'east-a':'1322,1380 1336,1386 1349,1379 1348,1355 1322,1344 1311,1354','east-b':'1294,1421 1306,1413 1306,1398 1294,1393 1282,1408','east-c':'1349,1580 1369,1571 1375,1558 1371,1538 1352,1522 1332,1527 1315,1552'}
w,e=curve(west),curve(east)
rev=curve(west[::-1])
d=rev+' L'+' L'.join(shore.split()[1:-1])+' L'+e[1:]+' L2048,2048 L0,2048 Z'
for v in isles.values(): d+=' '+curve(P(v),True)
add('south-half','water.sea','water','rm-f-water',d,' fill-rule="evenodd"')
u=' data-unreached="1"'
add('south-half','coast.west','water','rm-s-decoration',w,u)
add('south-half','coast.east','water','rm-s-decoration',e,u)
for k,v in isles.items(): add('south-half','islet.'+k,'water','rm-s-decoration',curve(P(v),True),u)
# gold buildings, as the game map draws them
B='rm-f-building rm-s-building'; S='rm-s-building'
add('north-half','building.north','landmarks',B,rect(935,787,973,819)); add('north-half','building.north.top','landmarks',S,rect(947,796,961,810))
add('north-half','building.middle','landmarks',B,'M947,844 L986,844 L986,868 L977,868 L977,877 L947,877 Z')
add('north-half','building.middle.corner','landmarks','rm-f-paper rm-s-building',rect(977,868,986,877))
add('south-half','building.south','landmarks',B,rect(973,1136,1011,1168)); add('south-half','building.south.top','landmarks',S,rect(985,1145,999,1159))
# harbour towers and gate towers
L='rm-f-paper rm-s-building'
for n,x,y in(('west',826,1236),('east',1090,1239)):
    add('south-half',f'tower.{n}','landmarks',L,rect(x-20,y-20,x+20,y+20))
    add('south-half',f'tower.{n}.wall','landmarks',S,rect(x-13,y-13,x+13,y+13))
    add('south-half',f'tower.{n}.roof','landmarks',S,rect(x-5,y-5,x+5,y+5))
for n,r in(('north.a',(989,719,1000,736)),('north.b',(1022,719,1033,736)),('west.a',(847,861,864,872)),('west.b',(847,894,864,905)),('east.a',(1056,1015,1073,1026)),('east.b',(1056,1048,1073,1059))):
    add('exits','gate.'+n,'landmarks',L,rect(*r))
# stairs
def flight(g,n,x0,y0,x1,y1,vert,step=5):
    a,b=(x0,x1) if vert else (y0,y1); k=0
    n_=round((b-a)/step)
    for k in range(n_+1):
        t=round(a+(b-a)*k/n_)
        add(g,f'stair.{g}.{n}.{k+1}','stairs','rm-s-stair',f'M{t},{y0} L{t},{y1}' if vert else f'M{x0},{t} L{x1},{t}')
flight('north-half','northeast',1018,763,1037,799,False)
flight('north-half','southwest',891,890,927,909,True)
flight('north-half','block-north',923,774,959,787,True)
flight('north-half','block-south',962,877,998,890,True)
flight('south-half','northwest',892,1011,927,1030,True)
flight('south-half','northeast',993,1011,1029,1030,True)
# decorations
D='rm-f-paper rm-s-decoration'; T='rm-s-decoration'
add('north-half','crates.north','decorations','rm-f-paper rm-s-detail',rect(1001,759,1014,766))
add('north-half','counter.north','decorations',D,rect(901,732,914,737))
add('north-half','counter.east','decorations',D,rect(1055,876,1060,889))
add('south-half','counter.west','decorations',D,rect(860,1132,865,1145))
add('south-half','crates','decorations','rm-f-paper rm-s-detail',rect(936,1151,945,1161))
for i,q in enumerate(('951,1167 957,1167','965,1167 973,1167','1011,1137 1020,1137','1028,1137 1037,1137')):
    a,b=q.split(); add('south-half',f'rope.{i+1}','decorations','rm-s-detail',f'M{a} L{b}')
for n,q in(('west.a','951,1139 955,1139'),('west.b','967,1139 973,1139'),('east.a','1011,1165 1016,1165'),('east.b','1032,1165 1037,1165')):
    a,b=q.split(); add('south-half','signgate.'+n,'decorations','rm-s-detail',f'M{a} L{b}')
def cart(g,n,x,y,x2,y2):
    add(g,f'cart.{n}.shaft','decorations',T,f'M{x},{y} L{x2},{y2}')
    add(g,f'cart.{n}','decorations',D,f'M{x-3},{y-7} L{x+3},{y-7} L{x+7},{y-3} L{x+7},{y+3} L{x+3},{y+7} L{x-3},{y+7} L{x-7},{y+3} L{x-7},{y-3} Z')
cart('north-half','north',907,870,902,856); cart('south-half','south',1014,1055,1000,1050)
s=open('scratch/decor.base.svg').read()
for g,v in G.items():
    s,n=re.subn(rf'(<g id="{g}"[^>]*>)\n',lambda m:m[0]+'\n'.join(v)+('\n' if v else ''),s); assert n==1,g
open('out/decor.svg','w').write(s)

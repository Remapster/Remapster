import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
d=lambda p:'M'+' L'.join('%d,%d'%q for q in p)
# inner side, from the exit round to the hall and the chasm
inner=[('wall-tad329','1406,1194 1406,1246 1403,1266 1403,1282 1402,1318'),
('wall-t42b74','1402,1318 1389,1323 1364,1338 1340,1355 1301,1365 1282,1365 1261,1370 1198,1370 1178,1367 1143,1367 1124,1360'),
('wall-tae7a0','1124,1360 1105,1328 1089,1304 1081,1275 1079,1246 1074,1225 1074,1183 1053,1162 1047,1142 1052,1121 1062,1100 1057,1079 1072,1058 1071,1035 1053,1017 1051,995 1032,976 1007,954 990,934 988,913 971,892 953,884 944,861 928,849')]
hallE=[('wall-1','928,849 936,827 928,808 914,788 907,748 898,728 887,714 866,720 845,727 845,746')]
lip=P('845,746 845,767 803,810')
hallW=[('wall-2','803,810 803,873 824,894 845,913')]
outer=[('wall-tbcfc3','845,913 866,934 886,934 928,954 969,996 993,1017 994,1038 973,1058 975,1079 971,1121'),
('wall-tf93ba','971,1121 984,1141 990,1183 990,1225 1009,1246 1015,1265 1007,1286 996,1307 996,1333 1005,1379'),
('wall-te59ab','1005,1379 1013,1400 1028,1420 1049,1437 1065,1453 1089,1460 1149,1465 1174,1462'),
('wall-t6357f','1174,1462 1198,1455 1261,1454 1282,1435 1301,1429 1322,1437 1343,1448 1369,1448'),
('wall-t2bfe9','1369,1448 1436,1431 1456,1416 1473,1395 1489,1379 1497,1355'),
('wall-t885dd','1497,1355 1501,1294 1498,1270 1491,1246 1490,1225 1490,1194')]
north=P('845,746 824,739 803,742 768,706 763,676 745,682 720,682 700,666 678,662 654,632 635,612 595,581 572,582 535,596 430,597 391,636 391,658 412,665 535,665 555,644 595,644 640,665 680,728 725,746 742,744 770,757 790,790 803,810')
ring=[]
for g in inner+hallE: ring+=P(g[1])
ring+=lip
for g in hallW+outer: ring+=P(g[1])
o=[]
for a in ring:
    if not o or o[-1]!=a:o.append(a)
ctx=P('1406,1194 1406,1183 1425,1162 1431,1143 1423,1122 1414,1104 1505,1104 1495,1143 1495,1162 1490,1183 1490,1194')
W=lambda i,p:f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(p)}"/>'
def grp(i,n,xs):return f'<g id="{i}" data-name="{n}">\n'+'\n'.join(xs)+'\n</g>'
body=[grp('ice-tunnel','Ice tunnel',[f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" d="{d(o)} Z"/>',
 f'<path id="floor-2" class="rm-f-floor_field" data-layer="context" d="{d(ctx)} Z"/>']+[W(i,P(s)) for i,s in inner+outer]),
 grp('ice-hall','Ice hall',[W(i,P(s)) for i,s in hallE+hallW]),
 grp('chasm','Chasm',[f'<path id="wall-3" class="rm-s-wall" data-layer="walls" data-pit="1" d="{d(north+lip[1:-1][::-1])} Z"/>'])]
s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n'+'\n'.join(body)+'\n</svg>\n'
open('out/drawing.svg','w').write(s)

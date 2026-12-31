import re
import subprocess;t=open('out/drawing.svg').read()
head=t[:t.index('<g id=')]
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
d=lambda pts:'M'+' L'.join(f'{x},{y}' for x,y in pts)
z=lambda pts:d(pts)+' Z'
# hall wall, from the stairs' foot by the south to the east
Wm=P('675,1192 685,1195 699,1209 704,1228 699,1247 685,1261 675,1264')
SWm=P('752,1449 761,1444 781,1444 798,1454 808,1471 808,1491 803,1500')
Sm=P('988,1580 998,1561 1005,1554 1024,1549 1043,1554 1050,1561 1060,1580')
SEm=P('1246,1504 1240,1491 1240,1471 1250,1454 1267,1444 1287,1444 1297,1453')
Nm=P('989,719 993,734 1006,747 1024,752 1042,747 1055,734 1059,719')
NEm=P('1359,843 1351,857 1351,875 1361,891 1377,901 1395,901 1409,893')
hw=P('817,943 775,979 739,1021 710,1068 689,1119 676,1173 675,1192')
hw2=P('675,1264 676,1283 689,1337 710,1388 739,1435 752,1449')
hw3=P('803,1500 817,1513 864,1542 914,1566 968,1579 988,1580')
he1=P('1060,1580 1080,1579 1134,1566 1185,1544 1233,1515 1246,1504')
he2=P('1297,1453 1311,1437 1340,1389 1362,1338 1375,1284 1379,1228')
wallW=hw+P('672,1228')+hw2+P('775,1477')+hw3
wallE=P('988,1580 1024,1583')+he1+P('1275,1479')+he2
foot=P('1443,1185 1432,1150 1394,1140 1368,1171 1379,1228')
inner=P('1443,1185 1441,1162 1426,1097 1400,1036 1366,980 1323,929 1272,886 1210,972 1126,972')
stepE=P('1126,972 1122,1004 1106,1033 1086,1054 1060,1067')
stepW=P('922,972 927,1004 942,1033 962,1054 988,1067')
ter=P('817,943 838,972 922,972')
root=P('1210,1181 1224,1155 1250,1146 1274,1172 1272,1212 1244,1220 1224,1210')
hallW=hw+Wm[1:]+hw2[1:]+SWm[1:]+hw3[1:]+stepW[::-1]+ter[::-1][1:-1]
hallE=he1+SEm[1:]+he2[1:]+foot[::-1]+inner[1:]+stepE[1:]
out1=P('728,811 737,805 792,772 866,741 944,722 989,719'); out2=P('1059,719 1104,722 1182,741 1256,772 1325,814 1359,843'); out3=P('1409,893 1438,927 1480,996 1511,1070 1530,1148 1536,1228')
terrace=P('761,858')+out1+Nm[1:]+out2[1:]+NEm[1:]+out3[1:]+P('1445,1228')+inner+stepE[1:]+Sm[::-1]+stepW[::-1]+ter[::-1][1:]
so=P('728,811 761,858 703,907 656,961 619,1022 592,1088 575,1157 570,1228 575,1299 592,1368 619,1434 656,1495 703,1549 757,1596 818,1633 884,1660 953,1677 1024,1682 1095,1677 1164,1660 1230,1633 1291,1596 1345,1549 1392,1495 1429,1434 1456,1368 1473,1296 1478,1228')
stairs=so[1:]+wallE[::-1]+wallW[::-1][1:]
wall=lambda i,p,c='wall_built',l='walls',f=d:f'<path id="{i}" class="rm-s-{c}" data-layer="{l}" d="{f(p)}"/>'
fl=lambda i,c,p,l='floor-L0':f'<path id="{i}" class="rm-f-{c}" data-layer="{l}" d="{p}"/>'
B='floor_built'
g=lambda i,n,*e:f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>\n'
body=g('hall','Hall',
 fl('floor-1','floor_field',z(hallW)),
 '<path id="floor-2" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="%s %s"/>'%(z(hallE),z(root)),
 wall('wall-tcef30',wallW),wall('wall-t1fadc',wallE),
 wall('wall-t54894',Wm),wall('wall-t2a83c',SWm),wall('wall-t22697',Sm),wall('wall-td8358',SEm),
 wall('wall-t856cd',root,'wall',f=z),wall('wall-t5bd6c',foot,'wall'))
body+=g('terrace','Terrace',fl('floor-3',B,z(terrace)),
 wall('wall-t98e97',(out1+P('1024,716')+out2+P('1386,866')+out3)[::-1] if 0 else P('1478,1228')+out3[::-1]+P('1386,866')+out2[::-1]+P('1024,716')+out1[::-1]),
 wall('wall-tb5899',Nm),wall('wall-tdb8f7',NEm),
 wall('wall-tba19b',P('1445,1228')+inner),wall('wall-tf6236',ter),
 wall('ledge-1',stepW),wall('ledge-2',stepE))
body+=g('winding-stairs','Winding Stairs',fl('floor-4',B,z(stairs)),
 wall('wall-t76693',so),wall('wall-1',P('1379,1228 1478,1228'),l='walls-hidden'))
open('out/drawing.svg','w').write(head+body+'</svg>\n')

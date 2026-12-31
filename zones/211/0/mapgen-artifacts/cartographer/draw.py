import re
P=lambda s:[tuple(map(int,p.split(','))) for p in s.split()]
# foot of the walls, junction to junction (shelf ledges and single walls), clockwise from the exit's north side
foot=[
('passage','ledge-te9be3','968,1607 1008,1607 1064,1605 1128,1602 1158,1602 1192,1612 1224,1605 1247,1594 1259,1568 1256,1503 1262,1470 1272,1440'),
('passage','wall-tf2056','1272,1440 1268,1408'),
('passage','ledge-1','1268,1408 1265,1376 1265,1310 1254,1264 1238,1217'),
('passage','wall-t15a00','1238,1217 1221,1184 1204,1152'),
('chamber','ledge-t4f421','1204,1152 1190,1119 1163,1087 1110,988 1091,963 1037,931 984,928 962,920'),
('chamber','wall-7','962,920 936,888 903,884 870,903 829,888 795,858 782,830 778,798 748,773 741,748'),
('chamber','ledge-tc600f','741,748 756,734 774,720 775,674 796,652'),
('chamber','wall-8','796,652 814,638 820,607 799,574 808,545 821,524 849,496 904,482 923,467 931,453 957,447'),
('chamber','ledge-tc8f37','957,447 968,458 983,478 1032,481 1048,500'),
('chamber','wall-9','1048,500 1064,519 1097,524 1131,504 1176,522 1208,552 1222,609 1251,635 1258,660'),
('chamber','ledge-tcc6f0','1258,660 1226,688 1226,736 1286,799 1309,835 1315,895 1308,924'),
('chamber','wall-t1ce27','1308,924 1309,994'),
('passage','ledge-t76c52','1309,994 1288,1022 1283,1060 1311,1120 1361,1217 1374,1296 1376,1376 1366,1406 1361,1436 1367,1472 1369,1504 1352,1568 1350,1632 1344,1648'),
('passage','wall-tff974','1344,1648 1337,1668 1335,1698 1320,1717 1288,1735'),
('passage','ledge-t47907','1288,1735 1256,1728 1193,1696 1160,1699 1124,1692 1096,1697 1064,1727 1033,1719 1008,1719 968,1719'),
]
# the wall behind each shelf, same direction
outer={
'ledge-te9be3':('wall-1','1008,1574 1095,1574 1126,1553 1185,1532 1215,1486 1240,1455 1272,1440'),
'ledge-1':('wall-2','1268,1408 1240,1396 1229,1374 1229,1313 1204,1250 1204,1218 1238,1217'),
'ledge-t4f421':('wall-3','1204,1152 1164,1153 1144,1120 1092,1023 1064,983 1032,965 983,965 962,920'),
'ledge-tc600f':('wall-4','741,748 738,730 739,688 766,656 796,652'),
'ledge-tc8f37':('wall-5','957,447 984,442 1018,443 1040,464 1048,500'),
'ledge-tcc6f0':('wall-6','1258,660 1262,690 1264,734 1284,768 1318,800 1333,831 1338,893 1308,924'),
'ledge-t76c52':('wall-t4e118','1309,994 1322,1010 1325,1056 1357,1130 1378,1184 1390,1215 1392,1245 1384,1260 1400,1311 1411,1318 1411,1472 1390,1486 1388,1515 1396,1545 1390,1600 1376,1616 1344,1648'),
'ledge-t47907':('wall-tef084','1288,1735 1280,1755 1192,1758 1128,1747 1069,1755 1008,1755'),
}
out={'chamber':[],'passage':[],'exit':[]}
def line(a,i,pts): out[a].append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="M{" L".join("%d,%d"%p for p in pts)}"/>')
rim=[]
for a,i,s in foot:
    line(a,i,P(s)); r=P(s)
    if i in outer:
        oi,os=outer[i]; line(a,oi,P(os)); r=P(os)
    rim+= r if not rim else r[1:]
line('passage','ledge-t8745f',P('1411,1408 1386,1408 1379,1428 1376,1444 1383,1460 1390,1486'))
def poly(a,i,l,rings): out[a].insert(0,f'<path id="{i}" class="rm-f-floor_field" data-layer="{l}" d="'+' '.join("M"+" L".join("%d,%d"%p for p in r)+" Z" for r in rings)+'"/>')
# the bed is water (W-12): floor only on the shelves, between ledge and wall
rings={'chamber':[],'passage':[]}
for a,i,f in foot:
    if i in outer:
        L=[p for p in P(f) if p!=(968,1607) and p!=(968,1719)]; W=P(outer[i][1])
        r=L+W[::-1]
        rings[a].append([p for k,p in enumerate(r) if p!=r[k-1]])
poly('chamber','floor-1','floor-L0',rings['chamber'])
poly('passage','floor-2','floor-L0',rings['passage'])
poly('exit','floor-3','context',[P('1008,1574 968,1574 968,1607 1008,1607'),P('1008,1719 968,1719 968,1755 1008,1755')])
s=re.sub(r'<g id=.*</g>\n','',open('drawing.svg').read(),flags=re.S)
names={'chamber':'Chamber of the protocrystal','passage':'Passage','exit':'Way to the Den of Rancor'}
g=''.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in out.items())
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))

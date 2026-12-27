import re, math, json
from shapely.geometry import Polygon, box, Point
from shapely.ops import unary_union
base=re.sub(r'(<g id="[^>]*>\n).*?(</g>)',r'\1\2',open('decor.svg').read(),flags=re.S)
items={}
def add(area,s): items.setdefault(area,[]).append(s)
def pth(id,layer,cls,d,extra=''): return f'<path id="{id}" data-layer="{layer}" class="{cls}"{extra} d="{d}"/>'
def D(pts,close=False): return 'M'+' L'.join(f'{round(x)} {round(y)}' for x,y in pts)+(' Z' if close else '')
def P(s): 
    v=list(map(float,s.replace(',',' ').split())); return list(zip(v[::2],v[1::2]))
# ---- coast (land away from the drawing's lines)
nw=P('782 400 776 376 780 346 798 320 834 290 868 256')
ne=P('1228 349 1244 332 1278 312 1300 286 1325 256')
cn=P('0 1016 60 1020 118 1015 176 1019 236 1016 298 1020 356 1016 414 1018')
cs=P('401 1158 350 1156 292 1160 232 1155 172 1159 112 1155 56 1158 0 1156')
wall65=P('1066 734 1088 735 1110 741 1136 737 1162 735 1190 737 1216 735 1242 741 1266 732 1292 731 1310 739 1330 735 1350 732 1366 736 1374 746 1375 760 1369 790 1374 815 1376 842 1367 868 1372 896')
w68=P('1468 1158 1468 1279 1483 1295 1470 1308 1487 1325 1474 1337 1457 1320 1407 1371 1423 1387 1410 1400 1393 1384 1367 1410 1384 1427 1371 1439 1354 1422 1292 1485 1278 1470 1263 1485 1224 1485')
w69=P('1224 1625 1231 1625 1231 1709 1213 1709 1213 1734 1195 1734 1195 1709 1123 1709 1123 1734 1104 1734 1104 1709 1086 1709 1086 1690 1211 1690 1211 1664 1083 1664 956 1537 956 1507 953 1504')
harb=P('1066 734 1153 647 1207 698 1219 685 1168 633 1173 627 1198 652 1210 640 1185 615 1243 556 1337 649 1349 637 1258 543 1264 538 1288 562 1299 550 1276 526 1321 481 1400 559 1413 546 1333 467 1339 461 1290 411 1228 349')
pn=P('1429 1004 1468 1004 1506 1023 1558 1023 1596 1004 1634 1023')
ps=P('1468 1172 1506 1152 1558 1152 1596 1172 1634 1152')
town=([(868,0)]+nw[::-1]+P('790 425 806 447 826 462 840 480 848 490 828 512 828 628 700 628 700 640 572 768 501 768 447 825 447 1018')
 +cn[::-1]+cs[::-1]+P('401 1158 447 1158 447 1150 467 1150 467 1193 545 1193 545 1152 598 1152 598 1229 777 1407 814 1371 851 1409 890 1370 947 1370 947 1408 905 1408 905 1478 929 1478 900 1507 925 1532 953 1504')
 +w69[::-1]+[(1224,1485)]+w68[::-1][:-1]+ps+[]+pn[::-1]+P('1429 896 1372 896')+wall65[::-1]+harb+ne+[(1325,0)])
north=P('500 400 320 574 302 608 302 850 332 850 332 612 334 605 545 398')
curl=P('447 1018 447 825 547 722 547 676 508 636 461 636 449 646 473 670 496 670 514 687 514 710 424 800 414 825 414 1018')
sw=P('447 1158 401 1158 401 1218 411 1248 637 1472 637 1496 619 1514 597 1514 572 1540 577 1546 625 1546 671 1501 671 1461 440 1230 432 1210 432 1158')
s2=P('785 1721 608 1549 565 1549 522 1592 522 1632 530 1640 556 1616 556 1599 574 1582 597 1582 736 1721')
rocks=[P('753 415 756 409 763 409 767 414 764 421 756 421'),P('766 464 769 459 776 459 778 465 774 470 767 469'),P('790 455 794 449 800 450 803 456 798 461 791 460')]
parts=[Polygon(p) for p in (town,north,curl,sw,s2,*rocks)]
from shapely.validation import explain_validity
for p in parts:
    if not p.is_valid: print(explain_validity(p), p.wkt[:60])
land=unary_union([p.buffer(0) for p in parts])
sea=box(0,0,2048,2048).difference(land)
polys=list(sea.geoms) if hasattr(sea,'geoms') else [sea]
d=' '.join(D(list(r.coords)[:-1],True) for p in polys if p.area>30 for r in [p.exterior,*p.interiors])
add('coast',pth('water.sea','water','rm-f-water',d,' fill-rule="evenodd"'))
dc='rm-s-decoration'
def deco(a,i,p,close=False,layer='decorations',un=False): add(a,pth(i,layer,dc,D(p,close),' data-unreached="1"' if un else ''))
deco('coast','coast.north-west',nw); deco('coast','coast.north-east',ne)
deco('coast','coast.causeway-north',cn,un=True); deco('coast','coast.causeway-south',cs,un=True)
deco('coast','quay.jorius-yett',P('447 1150 467 1150 467 1193 545 1193 545 1168'))
for i,r in enumerate(rocks,1): deco('coast',f'rock.{i}',r,True,un=True)
[add('big-bridge',pth(i,'landmarks','rm-s-building',D(p[:-3])+' '+D(p[-3:]))) for i,p in (('piers.north',pn),('piers.south',ps))]
deco('city-wall','wall-end.north',P('302 850 332 850'),un=True)
deco('jorius-yett','garden-wall.west',P('447 1018 466 1018 466 980 510 980 510 1005 622 1005'),un=True)
deco('jorius-yett','garden-wall.east',P('689 1005 828 1005'),un=True)
deco('jorius-yett','garden-wall.couriers',P('828 1049 828 942'),un=True)
# ---- landmarks
def lm(a,i,p,f='paper'): add(a,pth(i,'landmarks',f'rm-f-{f} rm-s-building',D(p,True)))
hexa=[(764+28*math.cos(math.radians(60*k)),908+28*math.sin(math.radians(60*k))) for k in range(6)]
lm('jorius-yett','tower.hexagonal',hexa)
add('harbour','<circle id="lighthouse" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1314" cy="452" r="12"/>')
add('platea-triumphus','<circle id="fountain" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="1020" cy="1088" r="20"/>')
def g(a,i,p,line=None):
    lm(a,i,p,'building')
    if line: add(a,pth(i+'.ridge','landmarks','rm-s-building',D(line)))
g('jorius-yett','hall.pioneers',P('622 1049 622 957 689 957 689 1049'),P('674 984 674 1049'))
g('platea-triumphus','hall.couriers',P('888 1003 820 934 866 888 934 957'),P('870 915 922 969'))
g('inventors-lane','hall.inventors',P('1207 1246 1254 1199 1325 1269 1276 1316'),P('1219 1234 1270 1286'))
g('south-street','hall.mummers',P('873 1295 805 1363 851 1409 919 1341'),P('885 1307 834 1358'))
g('auction-lane','auction-house',P('677 1211 637 1251 718 1332 757 1293 743 1279 718 1304 665 1251 691 1225'))
g('south-street','residence',P('956 1451 900 1507 925 1532 967 1490 990 1513 1004 1499'))
# ---- stalls the game map draws
def dbox(a,i,x,y,w,h,rot=0):
    c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot))
    p=[(x+u*c-v*s,y+u*s+v*c) for u,v in ((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))]
    add(a,pth(i,'decorations','rm-f-paper '+dc,D(p,True)))
dbox('harbour','stall.harbour-1',1089,638,10,10); dbox('harbour','stall.harbour-2',1101,625,10,10)
dbox('big-bridge','stall.bridge-north',1448,1046,14,12); dbox('big-bridge','stall.bridge-south',1448,1130,14,12)
dbox('lower-road','stall.road-north',1096,1391,14,10); dbox('lower-road','stall.road-south',1192,1424,14,10)
dbox('platea-triumphus','stall.plaza-west',975,1197,16,10,20); dbox('platea-triumphus','stall.plaza-east',1066,1200,16,8,-25)
for k,y in enumerate((544,608,672,736),1): dbox('north-avenue',f'planter.avenue-{k}',1020,y,6,16)
for k,y in enumerate((1136,1168,1200),1): dbox('east-street',f'planter.east-{k}',1359,y,6,16)
# ---- stairs
def st(a,i,lines): add(a,pth(i,'stairs','rm-s-stair',' '.join(D(l) for l in lines)))
def v(xs,y0,y1): return [[(x,y0),(x,y1)] for x in xs]
add('platea-triumphus','\n'.join(f'<circle id="stairs.fountain-{r}" data-layer="stairs" class="rm-s-stair" cx="1020" cy="1088" r="{r}"/>' for r in (45,50,55,60)))
st('jorius-yett','stairs.west-north',v((747,752,757,762,766),1050,1061))
st('jorius-yett','stairs.west-south',v((789,794,799),1115,1126))
st('east-street','stairs.east-north',v(range(1310,1341,5),1063,1073))
st('east-street','stairs.east-south',v((1274,1279,1284,1289,1293),1103,1112))
for i,xs,y in (('stairs.east-diagonal-1',(1303,1306,1309,1312),2647),('stairs.east-diagonal-2',(1267,1270,1273,1276),2647)): st('east-street',i,[[(x,y-x),(x+5,y-x+5)] for x in xs])
st('lower-road','stairs.road-west',[[(x,1384+max(0,1084-x)),(x,1431)] for x in range(1060,1086,5)])
st('lower-road','stairs.road-east',v((1110,1114,1118,1122),1384,1431))
def fl(l,r,n,s=3.5): return [[(l[0]+s*k,l[1]+s*k),(r[0]+s*k,r[1]+s*k)] for k in range(n)]
st('south-street','stairs.south-1',fl((1037,1509),(1058,1488),4))
st('south-street','stairs.south-2',fl((1062,1535),(1083,1514),4))
F=[('jorius-yett','front.north-shop','744 1045 815 1045|744 1049 815 1049'),
('jorius-yett','front.south-shop','791 1126 826 1126|791 1130 826 1130'),
('jorius-yett','front.west-shop','574 1045 606 1045|574 1049 606 1049'),
('jorius-yett','front.quay-shop','508 1150 543 1150|508 1154 543 1154'),
('lower-quarter','front.quarter-shop','801 718 801 791|797 718 797 791'),
('east-street','front.east-shop','1221 1058 1294 1058|1221 1062 1294 1062'),
('south-street','front.corner-west','983 1217 1002 1217 1002 1255|983 1221 998 1221 998 1255'),
('south-street','front.corner-east','1056 1217 1037 1217 1037 1255|1056 1221 1041 1221 1041 1255'),
('auction-lane','front.lane-corner','916 1217 941 1192 955 1206|918 1221 941 1198 952 1209'),
('inventors-lane','front.lane-shop','1087 1204 1098 1193 1124 1219|1090 1207 1098 1199 1121 1222'),
('inventors-lane','front.lane-north','1131 1173 1156 1198|1134 1170 1159 1195'),
('inventors-lane','front.lane-hall','1147 1242 1195 1290|1144 1245 1192 1293'),
('lower-road','front.road-shop','1031 1450 1031 1433 1065 1433|1035 1450 1035 1437 1105 1437')]
for a,i,s in F: st(a,i,[P(q) for q in s.split('|')])
order={'water':0,'stairs':1,'landmarks':2,'decorations':3}
for a,l in items.items():
    l.sort(key=lambda s:order[re.search('data-layer="(.*?)"',s)[1]])
    base=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',base)
open('out/decor.svg','w').write(base)

import re,math
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union,polygonize
P=lambda s:[tuple(int(v) for v in p.split(',')) for p in s.split()]
# area,id,layer,points ('Z' closes)
W=[]
def w(area,id,s,layer='walls',close=False,floor=True): W.append((area,id,layer,P(s),close,floor))
# north chamber, its corridor, the northern hall and the lower way
w('north-chamber','wall-t73c4f','1007,576 1007,567 1018,534 1013,510 1006,495 995,478 987,454 986,436 990,421 984,409 986,398 995,385 998,371 1013,362 1015,345 1020,332 1031,325 1044,326 1052,333 1056,345 1057,360 1060,376 1072,389 1077,399 1073,406 1082,420 1084,428 1079,438 1082,443 1082,454 1073,463 1069,475 1062,482 1050,487 1038,491 1035,498 1035,505 1042,564 1042,576')
w('north-hall','wall-t67a64','1007,576 1007,588 1001,600 993,604 940,604 921,607')
w('north-hall','wall-t95ef5','1042,576 1047,605 1038,636 1019,659 1000,671 979,676 948,676 930,666 916,668 914,675 914,713 916,729 911,745 910,755 925,757 939,756 955,751 985,745 1014,752 1043,773 1056,795 1060,811 1060,854 1052,892 1052,913 1043,945 1042,973 1044,985 1060,991 1072,1001 1086,1006 1110,1006 1128,1011 1138,1020 1139,1035 1109,1042 1066,1042 1057,1049')
w('north-hall','ledge-auto-north','874,668 888,658 895,645 901,630 911,616 921,607')
w('north-hall','wall-auto-doorw','1007,576 1016,576'); w('north-hall','wall-auto-doore','1042,576 1032,576')
# west loop: the lowest floor, the ramp and the upper tunnel
w('west-loop','wall-t2dc1e','921,607 914,597 914,555 908,527 901,523 891,525 882,537 878,554 878,577 874,591 862,605 857,620 829,622 818,626 781,646 759,674 751,696 751,709 764,735 773,753 781,764')
w('west-loop','wall-t01419','781,764 788,769 805,780 821,786 843,785 864,780 877,783 881,789 877,802 877,815 880,838 854,851 842,859 832,861')
w('west-loop','wall-auto-isle','874,668 866,659 817,660 803,666 788,686 787,697 788,719 793,733 813,748 833,750 857,746 879,750 880,731 878,682 874,668')
# crossing
w('crossing','wall-auto-brink','879,750 893,761 904,765 910,773 914,786')
w('crossing','wall-t80a60','879,750 878,758 881,767 893,777 914,786','walls-hidden')
w('lower-way','wall-t6cd48','914,786 930,791 951,787 973,785 984,790 988,805 987,822 989,844 1002,866 1010,896 1010,924 1006,945 1007,988 1004,998 996,1001')
# west tunnel
w('west-tunnel','wall-t42015','788,769 787,775 784,804 787,832 787,845 789,860 798,867 813,863 832,861')
w('west-tunnel','wall-auto-wt','781,764 768,757 745,748 725,746 705,750 683,750 660,753 652,764 656,775 668,784 684,787 706,786 732,780 747,783 754,790 748,803 748,812 750,832')
# pool chamber
w('pool-chamber','wall-auto-pc','914,786 912,800 912,815 915,838 920,850 926,857 937,860 944,870 948,880 948,900 943,920 936,930 928,934 922,945 913,953 916,984 911,1002 917,1010 939,1010 958,1006 985,1005 996,1001')
w('pool-chamber','wall-t7083b','832,932 841,934 862,947 878,953 880,988 878,1013 886,1029 920,1043 938,1047 952,1043 989,1042 998,1046 998,1054 991,1067 988,1104 994,1128 1004,1146 1030,1166 1058,1175 1075,1171 1100,1172 1115,1176')
w('south-hall','ledge-auto-mid','996,1001 1003,1015 1014,1023 1031,1029 1041,1038 1057,1049')
w('south-hall','wall-ta1fea','1057,1049 1059,1067 1061,1099 1060,1116 1063,1129 1073,1135 1094,1135 1107,1139 1136,1162 1144,1172 1167,1178 1184,1199 1188,1212 1183,1229 1188,1243 1242,1245 1277,1252 1296,1252 1331,1261 1375,1264 1391,1273 1396,1283 1388,1294 1363,1298 1328,1298 1283,1293 1255,1299 1229,1315 1191,1317 1188,1328 1187,1359 1178,1376 1180,1388')
w('south-hall','wall-t1acc6','1115,1176 1113,1185 1116,1202 1117,1277 1115,1302 1116,1360 1120,1383')
w('south-loop','wall-td438a','1180,1388 1207,1390 1246,1385 1278,1396 1299,1413 1307,1426 1316,1452 1316,1478 1304,1501 1290,1512 1274,1517 1243,1544 1222,1554 1197,1551 1168,1532 1148,1503 1136,1480 1133,1447 1117,1442 1102,1429 1088,1427 1073,1428 1034,1442 1020,1443 984,1428 974,1426 960,1426')
w('south-loop','wall-td9afc','960,1391 973,1391 1000,1399 1020,1402 1050,1397 1087,1390 1112,1390 1120,1383')
w('south-loop','ledge-auto-south','1120,1383 1130,1390 1143,1402 1163,1408 1174,1416 1181,1427')
w('south-loop','wall-auto-isle2','1181,1427 1228,1425 1240,1431 1244,1445 1244,1485 1243,1513 1219,1517 1202,1517 1194,1515 1174,1497 1171,1475 1171,1446 1172,1433 1181,1427')
# cuts: mouths, shore, area borders (no line drawn)
cuts=[P(s) for s in ('832,861 832,932','750,832 787,832','960,1391 960,1426','1007,576 1042,576','926,857 920,859 914,865 908,872 903,879 899,885 897,890 897,895 899,901 903,907 907,914 911,921 916,928 922,933 928,934')]
# pedestals of rock in the north chamber
def blob(cs):
    g=unary_union([Point(x,y).buffer(r,quad_segs=2) for x,y,r in cs])
    if len(cs)>1: g=g.buffer(3,quad_segs=1).buffer(-3,quad_segs=1)
    return [(round(x),round(y)) for x,y in g.simplify(1).exterior.coords[:-1]]
peds=[]  # F003: the decorator draws the mounds
pid=['wall-tb1a45','wall-t453f6','wall-t95680','wall-t2dfc8','wall-td56ec','wall-t93759']
faces=list(polygonize(unary_union([LineString(p) for _,_,_,p,_,_ in W if len(p)>1]+[LineString(c) for c in cuts])))
seeds=[('north-chamber','floor-L0',(1030,430)),('north-hall','floor-L0',(960,640)),('crossing','floor-L1',(895,770)),
('pool-chamber','floor-L0',(860,900)),('west-tunnel','floor-L0',(700,768))]
d=lambda pts,z=False:'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in pts)+(' Z' if z else '')
fl={};n=0
print(len(faces))
for f in faces: print(f.representative_point().coords[0],round(f.area),[s[0] for s in seeds if f.contains(Point(s[2]))])
hid=Polygon()
for area,l,s in seeds:
    f=[f for f in faces if f.contains(Point(s))][0]
    if l=='floor-L1': hid=f
for area,l,s in seeds:
    f=[f for f in faces if f.contains(Point(s))][0]
    if area=='north-hall': f=unary_union([f,hid])   # the lower way runs on under the crossing
    n+=1
    fl.setdefault(area,[]).append(f'<path id="floor-{n}" class="rm-f-floor_field" data-layer="{l}" fill-rule="evenodd" d="'+' '.join(d(list(r.coords)[:-1],1) for r in [f.exterior,*f.interiors])+'"/>')
fl.setdefault('pool-chamber',[]).append('<path id="floor-20" class="rm-f-floor_field" data-layer="context" d="'+d(P('832,861 813,863 798,867 789,860 787,845 787,832 750,832 747,860 756,880 762,899 780,917 800,928 818,928 832,932'),1)+'"/>')
fl.setdefault('south-loop',[]).append('<path id="floor-21" class="rm-f-floor_field" data-layer="context" d="'+d(P('960,1391 924,1391 924,1426 960,1426'),1)+'"/>')
names={'north-chamber':'North chamber','north-hall':'North hall and lower way','lower-way':'Lower way, west side','west-loop':'West loop','crossing':'Crossing','west-tunnel':'West tunnel','pool-chamber':'Pool chamber','south-hall':'South hall','south-loop':'South loop'}
k=0;out=[]
for a,nm in names.items():
    out.append(f'<g id="{a}" data-name="{nm}">'); out+=fl.get(a,[])
    for ar,i,l,p,c,_ in W:
        if ar!=a: continue
        if '-auto' in i: k+=1; i=i.split('-')[0]+f'-{k}'
        out.append(f'<path id="{i}" class="rm-s-wall" data-layer="{l}" d="{d(p)}"/>')
    if a=='north-chamber':
        for i,b in zip(pid,peds): out.append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{d(blob(b),1)}"/>')
    out.append('</g>')
t=open('drawing.svg').read()
open('out/drawing.svg','w').write(t[:t.index('</defs>')]+'</defs>\n'+'\n'.join(out)+'\n</svg>')

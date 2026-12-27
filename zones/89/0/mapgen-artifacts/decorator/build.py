import re,subprocess
src=subprocess.run(['git','show','7f4f4da:./out/decor.svg'],capture_output=True,text=True).stdout or open('decor.svg').read()
G={}
def add(a,s): G.setdefault(a,[]).append(s)
W='M821,742 L819,732 L821,660 L820,634 L816,623 L805,612 L806,607 L800,607 L799,613 L802,620 L808,626 L809,631 L811,636 L810,650 L812,673 L809,721 L811,728 L810,744 L813,759 L817,766 L825,763 L820,758 L820,752 L822,748 Z'
N='M937,823 L942,821 L947,815 L949,807 L949,793 L954,789 L969,786 L975,782 L980,773 L980,765 L982,760 L988,756 L998,756 L1005,763 L1013,767 L1023,767 L1020,761 L1008,756 L1003,751 L991,746 L988,743 L982,743 L979,744 L973,750 L971,758 L974,772 L972,778 L966,781 L956,781 L948,784 L943,790 L941,802 L937,808 L928,812 L916,807 L909,802 L900,801 L899,802 L899,804 L905,806 L908,810 L907,819 L909,820 L925,821 L933,824 Z'
A='M719,1290 L715,1293 L715,1301 L705,1307 L705,1309 L709,1311 L716,1307 L734,1300 L742,1302 L747,1306 L749,1312 L748,1321 L752,1326 L760,1329 L768,1330 L780,1338 L781,1345 L773,1354 L769,1370 L769,1375 L776,1371 L782,1356 L785,1354 L791,1347 L793,1338 L792,1335 L789,1329 L782,1324 L765,1324 L759,1322 L755,1317 L756,1302 L753,1294 L745,1288 L738,1288 L731,1291 Z'
B='M726,1453 L721,1458 L718,1465 L718,1474 L714,1479 L708,1484 L702,1485 L691,1476 L674,1471 L673,1475 L677,1480 L686,1483 L694,1488 L702,1495 L710,1497 L713,1496 L723,1487 L725,1478 L723,1469 L728,1459 L735,1458 L743,1461 L752,1459 L758,1454 L761,1449 L761,1447 L755,1436 L757,1428 L756,1421 L745,1419 L740,1410 L738,1410 L737,1416 L741,1420 L742,1426 L749,1438 L748,1446 L742,1450 Z'
C='M747,1656 L749,1667 L749,1695 L748,1718 L747,1727 L748,1740 L750,1746 L760,1757 L766,1761 L768,1756 L765,1748 L758,1738 L755,1735 L755,1718 L756,1717 L758,1695 L757,1687 L759,1680 L759,1672 L757,1666 L758,1658 L754,1642 L756,1638 L761,1636 L761,1632 L750,1634 Z'
lake='M1249,1082 L1285,1079 L1320,1066 L1365,1062 L1400,1053 L1445,1039 L1494,1048 L1522,1034 L1552,1006 L1590,1000 L1625,982 L1662,962 L1690,935 L1706,910 L1728,895 L1765,876 L1812,869 L1838,869 L1866,846 L1872,1257 L1800,1249 L1715,1245 L1680,1250 L1640,1218 L1612,1204 L1598,1206 L1576,1184 L1558,1158 L1538,1150 L1515,1132 L1480,1119 L1392,1112 L1362,1106 L1298,1103 L1276,1096 L1250,1094 Z'
for a,i,d in [('witchfire-glen','glen-stream',W),('north-field','north-stream',N),('west-field','west-stream-north',A),('west-field','west-stream-south',B),('south-field','bridge-stream',C),('guntower-field','east-lake',lake)]:
    add(a,f'<path id="water.{i}" data-layer="water" class="rm-f-water" d="{d}"/>')
P=subprocess.run(['./mgpy','scratch/ponds.py'],capture_output=True,text=True).stdout
k=0
for l in P.splitlines():
    if not l.startswith('floor-1 M'): continue
    n=[float(v) for v in re.findall(r'-?\d+',l[8:])]
    p=list(zip(n[::2],n[1::2])); m=len(p); k+=1
    d='M%g,%g'%p[0]
    for j in range(m):
        a,b,c,e=p[j-1],p[j],p[(j+1)%m],p[(j+2)%m]
        d+=' C%.1f,%.1f %.1f,%.1f %g,%g'%(b[0]+(c[0]-a[0])/6,b[1]+(c[1]-a[1])/6,c[0]-(e[0]-b[0])/6,c[1]-(e[1]-b[1])/6,*c)
    add('witchfire-glen',f'<path id="water.pond-{k}" data-layer="water" class="rm-f-pond rm-s-water_edge" d="{d} Z"/>')
assert k==9
add('guntower-field','<path id="guntower" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1153,1061 L1174,1061 L1178,1065 L1178,1074 L1174,1078 L1153,1078 L1149,1074 L1149,1065 Z"/>')
M='''witchfire-glen 647 780 1.05
skyrend 382 927 1
skyrend 484 873 1.07
skyrend 572 897 .92
central-field 683 1007 1
skyrend 352 1150 1.05
skyrend 470 1222 1
skyrend 556 1198 1.08
skyrend 638 1216 .93
west-field 650 1367 .95
west-field 565 1505 1
west-field 633 1463 1.05
north-field 975 640 .95
north-field 1088 575 1.07
north-field 1200 750 .93
north-field 1392 770 1
north-field 1045 855 1.08
north-field 1135 890 1
north-field 1045 928 .94
guntower-field 1325 1010 .97
central-field 885 1195 1
central-field 972 1222 1.07
central-field 1062 1258 .95
west-field 750 1614 .95
south-field 860 1838 .95
south-field 965 1786 1.05
south-field 1208 1690 .95
south-field 1290 1662 1.08
south-field 1366 1698 1'''
for i,l in enumerate(M.splitlines(),1):
    a,x,y,s=l.split(); x,y,s=float(x),float(y),float(s)
    add(a,f'<use id="mountain-{i}" data-layer="decorations" href="#rm-mountain" x="{x-60*s:.1f}" y="{y-78*s:.1f}" width="{120*s:.1f}" height="{80*s:.1f}"/>')
for i,(a,x,y,s) in enumerate([('skyrend',418,1142,1.05),('west-field',704,1372,.95),('north-field',1192,882,1),('guntower-field',1386,1004,1),('north-field',922,652,1)],1):
    if a=='west-field': continue
    add(a,f'<use id="hill-{i}" data-layer="decorations" href="#rm-hill" x="{x-18*s:.1f}" y="{y-32*s:.1f}" width="{36*s:.1f}" height="{34*s:.1f}"/>')
for a,v in G.items():
    src,n=re.subn(r'(<g id="%s"[^>]*>\n)'%a,lambda m:m.group(1)+'\n'.join(v)+'\n',src); assert n==1,a
open('out/decor.svg','w').write(src)

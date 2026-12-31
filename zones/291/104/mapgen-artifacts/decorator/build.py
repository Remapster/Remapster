import re
p='out/decor.svg'; s=open('decor.svg').read()
W1="M1349,1612 L1307,1513 L1234,1437 L1170,1353 L1065,1330 L918,1330 L838,1307 L757,1270 L634,1173 L592,1118 L562,1038 L549,962 L549,803 L560,621 L636,512 L748,468 L838,438 L1075,438 L1261,449 L1371,525 L1416,638 L1443,722 L1443,962 L1467,1122 L1432,1364 L1433,1446 L1443,1530 L1443,1760 L1417,1843 L1383,1924 L1338,1986 L1285,2048"
W=W1+" L885,2048 L921,2038 L1067,2038 L1165,1994 L1240,1926 L1326,1856 L1349,1753 L1349,1680 L1374,1683 L1408,1666 L1414,1644 L1408,1611 L1375,1601 Z"
# the bamboo: from about 120 px up the bank to near the frame, open where the stream leaves
B=("M80,80 L1968,80 L1968,1968 L1500,1968 L1555,1800 L1565,1540 L1590,1120 L1560,700 L1525,560 L1450,430 L1300,325 L1080,310 L810,312 "
   "L560,405 L440,570 L425,800 L428,990 L480,1150 L560,1260 L700,1375 L890,1450 L1030,1455 L1120,1500 L1200,1600 L1220,1700 L1205,1790 L1080,1890 L900,1920 L760,1968 L80,1968 Z")
def use(i,x,y,k=1,m=0):
    w,h,ax,ay=24*k,16*k,12*k,15*k
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    return f'<use id="{i}" data-layer="decorations" href="#rm-tuft" x="{x-ax:g}" y="{y-ay:g}" width="{w:g}" height="{h:g}"{t}/>'
T=[(582,722,1,0),(612,690,1.1,1),(584,658,.95,0),(622,640,1,0),(652,606,1.05,1),(616,592,.9,0),(668,566,1,0),(706,540,1.1,1),(748,512,.95,0),(790,494,1,1),(812,548,1.05,0),(834,474,.95,1)]
pond=[f'<path id="water.pond" data-layer="water" class="rm-f-pond" d="{W}"/>',f'<path id="wood.bamboo" data-layer="decorations" class="rm-s-wood" data-tree="bamboo" d="{B}"/>']
pond+=[use(f'reeds-{n+1}',*t) for n,t in enumerate(T)]
st=['<path id="rock-small" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="M1378,1580 L1387,1572 L1401,1577 L1405,1590 L1396,1602 L1382,1599 Z"/>',
'<path id="rock-east" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="M1443,1555 L1420,1567 L1412,1586 L1418,1605 L1443,1611 Z"/>',
use('reeds-13',1408,1512),use('reeds-14',1424,1538,.9,1)]
s=s.replace('data-name="Pond">\n','data-name="Pond">\n'+'\n'.join(pond)+'\n').replace('data-name="Stream">\n','data-name="Stream">\n'+'\n'.join(st)+'\n')
open(p,'w').write(s)

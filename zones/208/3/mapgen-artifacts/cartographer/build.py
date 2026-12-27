import re
P='out/drawing.svg'
s=open(P).read(); head=s[:s.index('</defs>')+7]
def pts(t): return [tuple(map(int,p.split(','))) for p in t.split()]
def d(p,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if close else '')
out=[];n=[0]
def g(id,name,els): out.append(f'<g id="{id}" data-name="{name}">\n'+'\n'.join(els)+'\n</g>')
def fl(id,layer,p,kind='built',holes=()):
    dd=' '.join([d(pts(p) if isinstance(p,str) else p,True)]+[d(h,True) for h in holes])
    r=' fill-rule="evenodd"' if holes else ''
    return f'<path id="{id}" class="rm-f-floor_{kind}" data-layer="{layer}"{r} d="{dd}"/>'
def w(id,p,c='rm-s-wall_built',layer='walls',close=False,extra=''):
    return f'<path id="{id}" class="{c}" data-layer="{layer}"{extra} d="{d(pts(p) if isinstance(p,str) else p,close)}"/>'
N='rm-s-wall'
pil=[[(x-18,y-18),(x+18,y-18),(x+18,y+18),(x-18,y+18)] for x,y in [(704,832),(704,960),(704,1088),(704,1216),(704,1344),(832,1088),(960,1088)]]
cap='546,1165 538,1161 534,1153 537,1144 551,1139'
g('main-hall','Main Hall',[
 fl('floor-main-hall','floor-L0','627,755 781,755 781,1011 1037,1011 1037,1165 781,1165 781,1421 576,1421 576,1396 627,1396 627,1165 '+cap+' 627,1139',holes=pil),
 fl('floor-passage-west','context','576,1396 576,1421 532,1421 532,1396'),
 w('wall-t84777','576,1396 627,1396 627,1165 546,1165'),
 w('wall-dead-end',cap,N),
 w('wall-t9b55a','551,1139 627,1139 627,903 614,903 614,909 371,909 371,755 525,755 525,883 614,883 614,889 627,889 627,755 868,755 868,742 1141,742'),
 w('wall-t83563','1166,742 1184,742 1184,796 868,796 868,781 781,781 781,1011 1037,1011 1037,1139 1165,1139 1165,1267 1267,1267 1267,1168'),
 w('wall-tb84c3','1293,1168 1293,1293 1139,1293 1139,1165 781,1165 781,1273 794,1273 794,1267 1037,1267 1037,1421 883,1421 883,1293 794,1293 794,1287 781,1287 781,1421 576,1421'),
]+[w(f'wall-pillar-{i+1}',p,close=True) for i,p in enumerate(pil)])
g('west-hall','West Hall',[
 fl('floor-west-hall','floor-L0','371,755 525,755 525,883 614,883 614,889 627,889 627,903 614,903 614,909 371,909'),])
g('north-hall','North Hall',[
 fl('floor-north-hall','floor-L0','781,755 868,755 868,742 1184,742 1184,796 868,796 868,781 781,781'),])
g('southeast-hall','Southeast Hall',[
 fl('floor-southeast-hall','floor-L0','781,1273 794,1273 794,1267 1037,1267 1037,1421 883,1421 883,1293 794,1293 794,1287 781,1287'),])
g('exit-corridor','Exit Corridor',[
 fl('floor-exit-corridor','floor-L0','1037,1139 1165,1139 1165,1267 1267,1267 1267,1168 1293,1168 1293,1293 1139,1293 1139,1165 1037,1165'),
 fl('floor-exit-corridor-beyond','context','1267,1168 1293,1168 1293,1120 1267,1120'),])
outer='1141,742 1141,730 1135,717 1132,704 1129,680 1130,664 1133,652 1138,642 1148,631 1162,624 1180,619 1189,615 1203,615 1212,621 1231,620 1249,624 1270,632 1291,639 1308,639 1338,630 1358,629 1376,632 1400,641 1409,652 1414,670 1419,694 1419,709 1417,714'
east='1417,714 1427,720 1437,731 1446,742 1452,754 1456,771 1456,783 1456,789 1443,796 1428,806 1405,807 1387,807 1379,798 1368,781'
inner='1368,781 1357,780 1318,782 1305,783 1296,767 1281,756 1272,746 1270,736 1268,697 1277,688 1280,675 1263,667 1242,659 1230,657 1206,659 1184,655 1172,657 1168,664 1167,680 1170,696 1170,714 1166,731 1166,742'
rim='1417,714 1395,718 1374,730 1362,742 1358,762 1368,781'
hole=pts('1398,738 1405,740 1411,744 1415,750 1417,758 1415,765 1411,771 1405,775 1398,777 1390,775 1384,771 1380,765 1378,758 1380,750 1384,744 1390,740')
g('upper-cave','Upper Cave',[
 fl('floor-upper-cave','floor-L0',pts(outer)+pts(rim)[1:]+pts(inner)[1:],'field'),
 fl('floor-sinkhole-basin','floor-L1',pts(east)+pts(rim)[::-1][1:-1],'field',[hole]),
 w('wall-t969cc',pts(outer)+pts(east)[1:]+pts(inner)[1:],N),
 w('wall-t359fa',hole,N,close=True,extra=' data-hole="1"')])
th='1398,738 1413,735 1434,738 1446,742'
north='1446,742 1464,748 1497,753 1509,753 1515,749 1519,743 1520,720 1517,705 1514,680 1515,654 1523,640 1542,625 1554,621 1572,619 1605,622 1632,633 1657,638 1692,625 1710,622 1733,621 1749,625 1761,625 1770,622 1776,612 1773,572 1776,548 1774,535 1769,530 1760,527 1741,529'
sh='1405,775 1419,773 1437,776 1456,783'
south='1456,783 1462,785 1500,790 1522,788 1540,778 1546,771 1554,756 1557,740 1557,728 1551,676 1553,665 1557,659 1571,656 1603,658 1636,670 1660,672 1685,665 1699,659 1733,658 1754,662 1775,661 1792,653 1801,643 1809,628 1813,611 1810,575 1813,546 1810,524 1794,521 1789,510 1777,494 1768,490 1754,490 1741,491'
west='1398,777 1390,775 1384,771 1380,765 1378,758 1380,750 1384,744 1390,740'
g('lower-tunnel','Lower Tunnel',[
 fl('floor-lower-tunnel','floor-L0',pts(th)+pts(north)[1:]+pts(south)[::-1]+pts(sh)[::-1][1:]+pts(west),'field'),
 fl('floor-lower-tunnel-beyond','context','1741,491 1701,497 1696,497 1696,535 1741,529','field'),
 w('wall-tc59e7',north,N), w('wall-tdb0ae',south,N),
 w('wall-tunnel-north-hidden',th,N,'walls-hidden'), w('wall-tunnel-south-hidden',sh,N,'walls-hidden')])
txt='\n'.join(out); m={}
def ren(k):
    i=k.group(1)
    if re.fullmatch(r'(wall|floor)-(t[0-9a-f]{5}|\d+)',i): return k.group(0)
    kind=i.split('-')[0]; n[0]+=1; m[i]=f'{kind}-{n[0]}'; return f'<path id="{m[i]}"'
txt=re.sub(r'<path id="([^"]+)"',ren,txt); out=[txt]; print(m)
open(P,'w').write(head+'\n'+'\n'.join(out)+'\n</svg>\n')

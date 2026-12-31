import re
from shapely.geometry import Polygon
P='out/drawing.svg'; s=open('drawing.svg',encoding='utf8').read()  # the drawing as this run got it
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
for i in ('ledge-t25a07','ledge-t295ee'):
    sub(f'id="{i}" class="rm-s-wall" data-layer="walls" data-pit="1"',f'id="{i}" class="rm-s-wall" data-layer="walls"')
# H-7: the closed line keeps only its wall part (east and south)
s,n=re.subn(r'(<path id="ledge-t68c4f" class="rm-s-wall" data-layer="walls") data-pit="1" d="[^"]*"/>',
 r'\1 d="M1043,959 L1054,969 L1056,964 L1066,958 L1073,934 L1074,911 L1068,897"/>',s); assert n==1
SH={ # shore (thin), then the walls that close the pond
'h7':('central-caves','1060,893 1046,893 1040,900 1034,908 1029,918 1028,930 1032,938 1038,947 1043,959','1054,969 1056,964 1066,958 1073,934 1074,911 1068,897'),
'g5':('central-caves','865,640 871,633 876,632 894,646 896,653 909,661 922,672 927,685 924,697 919,698 915,691 909,685 902,685 890,695 886,698','874,685 868,671 867,648'),
'f6':('west-caves','776,773 771,780 768,784 755,787 749,781 748,775 742,772 738,781 738,794 749,807 762,814 769,826 781,834 787,840 800,836','797,824 794,795 790,787 780,776'),
'l11':('east-ring','1503,1400 1511,1401 1516,1400 1534,1414 1536,1421 1549,1429 1559,1437 1565,1445 1567,1453 1566,1461 1560,1467 1555,1459 1549,1453 1543,1453 1530,1463 1526,1466','1514,1453 1509,1440 1507,1416'),
'm10':('east-ring','1633,1296 1632,1304 1620,1306 1613,1312 1615,1318 1629,1328 1641,1346 1652,1357 1656,1366 1663,1370 1671,1363 1681,1356','1687,1347 1675,1333 1669,1325 1661,1315 1659,1305 1654,1299 1648,1290 1642,1286 1639,1294'),
'n14w':('south-east-chamber','1684,1822 1671,1811 1668,1799 1671,1791 1680,1781 1690,1774 1690,1757 1702,1747 1704,1731 1719,1722 1737,1723 1745,1719 1749,1712 1759,1703 1767,1700 1784,1697',None),
'n14e':('south-east-chamber','1788,1795 1798,1808 1800,1814 1798,1821 1791,1828',None)}
pt=lambda t:[tuple(map(int,q.split(','))) for q in t.split()]
pond={k:pt(a+' '+b) for k,(g,a,b) in SH.items() if b}
pond['n14']=pt(SH['n14w'][1])+pt('1790,1714 1789,1735 1780,1750 1780,1769 1785,1777 1785,1791')+pt(SH['n14e'][1])+pt('1774,1823 1767,1822 1758,1826 1733,1810 1714,1813 1700,1822')
for k,v in pond.items(): assert Polygon(v).is_valid,k
m=re.search(r'(<path id="floor-1" [^>]*? d=")([^"]*)"',s)
f=Polygon()
for r in m[2].split('Z'):
    q=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+),(-?[\d.]+)',r)]
    if q: f=f.symmetric_difference(Polygon(q))
print('floor',f.area,f.geom_type)
for k,v in pond.items(): f=f.difference(Polygon(v)); print(k,round(Polygon(v).area))
G=[g for g in getattr(f,'geoms',[f])]
out=[]
for g in G:
    print('piece',round(g.area,1),[round(x) for x in g.bounds])
    if g.area<20: continue
    for r in [g.exterior,*g.interiors]:
        if Polygon(r).area<6: print('drop ring',r.bounds); continue
        q=[]
        for x,y in list(r.coords)[:-1]:
            p=(round(x),round(y))
            if not q or q[-1]!=p: q.append(p)
        out.append('M'+' L'.join(f'{x},{y}' for x,y in q)+' Z')
s=s[:m.start(2)]+' '.join(out)+s[m.end(2):]
for n,(k,(g,a,b)) in enumerate(SH.items(),41):
    d='M'+' L'.join(a.split())
    a0=s.index(f'<g id="{g}"'); e=s.index('</g>',a0)
    s=s[:e]+f'<path id="wall-{n}" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="{d}"/>\n'+s[e:]
open(P,'w',encoding='utf8').write(s)

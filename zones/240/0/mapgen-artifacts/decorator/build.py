import re,xml.etree.ElementTree as ET
from shapely.geometry import *
from shapely.ops import unary_union,polygonize
t=ET.parse('drawing.svg');W=[];F=[]
def subs(d):
    out=[]
    for s in re.split('(?=M)',d):
        n=[float(v) for v in re.findall(r'-?[\d.]+',s)]
        if n:
            p=list(zip(n[::2],n[1::2])); out.append(p+[p[0]] if 'Z' in s else p)
    return out
P={}
for e in t.iter():
    d=e.get('d'); 
    if not d: continue
    P[e.get('id')]=subs(d); l=e.get('data-layer')
    if l=='walls' and e.get('id') not in('wall-12','wall-t45181','wall-13','wall-14','wall-28','wall-29'): W+=[LineString(s) for s in subs(d)]
    if e.get('id').startswith('floor') and l!='interiors':
        r=[Polygon(s) for s in subs(d)]; g=r[0]
        for x in r[1:]: g=g.symmetric_difference(x)
        F.append(g)
floor=unary_union(F)
extra=[[(1984,882),(1984,1549)],[(1805,1983),(1805,1984),(420,1984),(420,1900),(450,1800),(440,1700),(400,1620),(350,1590),(341,1576)],[(1693,988),(1706,974)],[(1248,192),(1312,192)],[(1114,758),(1190,758)],[(1584,733),(1598,731)],[(269,885),(333,886)]]
net=unary_union(W+[LineString(x) for x in extra]+[floor.boundary])
faces=[f for f in polygonize(net)]
seeds={'blacktea-river':[(1150,500),(1152,700)],'orastery':[(510,930),(690,930)],'shores':[(1000,1500),(1690,742),(905,950),(1150,900),(1500,900),(466,890)]}
def ring(c): return 'M'+' L'.join(f'{x:g},{y:g}' for x,y in list(c)[:-1])+' Z'
res=[]
for a,ss in seeds.items():
    g=unary_union([f for f in faces if any(f.contains(Point(s)) for s in ss)]).difference(floor)
    for s in ss: print(a,s,g.contains(Point(s)))
    g=g.buffer(0); print(a,g.area,g.bounds)
    d=' '.join(' '.join(ring(r.coords) for r in [q.exterior,*q.interiors]) for q in getattr(g,'geoms',[g]) if q.area>4)
    i={'blacktea-river':'water.river','orastery':'water.basins','shores':'water.bay'}[a]
    res.append((a,f'<path id="{i}" data-layer="water" class="rm-f-water_city" fill-rule="evenodd" d="{d}"/>'))
L='data-layer="landmarks"';G='rm-f-building';S='rm-s-building'
LW=unary_union(W).buffer(1.5,cap_style=2,join_style=2)
def add(a,i,c,d,l='landmarks',tag=None):
    if i.endswith('.fill'):
        g=Polygon(subs(d)[0]).buffer(0).difference(LW)
        d=' '.join(' '.join(ring([(round(x,1),round(y,1)) for x,y in r.coords]) for r in [q.exterior,*q.interiors]) for q in getattr(g,'geoms',[g]) if q.area>8)
        c+='" fill-rule="evenodd'
    res.append((a,f'<path id="{i}" data-layer="{l}" class="{c}" d="{d}"/>'))
def pd(i,k=0): return 'M'+' L'.join(f'{x:g},{y:g}' for x,y in P[i][k])
add('warehouse-3','warehouse3.fill',G,'M407,753 L455,753 L455,837 L407,837 Z')
add('warehouse-3','warehouse3.porch',S,'M424,838 L424,847 L438,847 L438,838')
for n,x in((1,838),(2,896)):
    add('warehouses',f'warehouse{n}.fill',G,f'M{x},627 L{x+51 if n==1 else x+50},627 L{x+51 if n==1 else x+50},715 L{x},715 Z')
    add('warehouses',f'warehouse{n}.porch',S,f'M{x+18},716 L{x+18},725 L{x+32},725 L{x+32},716')
add('consulate','consulate.fill',G,pd('wall-t383f3')+' Z')
add('consulate','consulate.roof','rm-s-detail','M690,651 L718,679 L689,706 L662,680 Z')
add('orastery','orastery.fill',G,'M548,858 L559,858 L559,818 L574,817 L578,805 L588,795 L602,792 L615,795 L625,805 L629,817 L644,818 L644,858 L656,858 L656,903 L653,922 L647,935 L639,946 L628,955 L615,960 L602,962 L588,960 L575,955 L564,946 L556,935 L551,922 L548,903 Z')
res.append(('orastery',f'<circle id="orastery.tower" {L} class="{S}" cx="602" cy="865" r="22"/>'))
from shapely.ops import substring
dash=[]
for q in P['wall-t3dbee']:
    ln=LineString(q); n=max(1,round((ln.length-7)/12)); st=(ln.length-7)/n
    dash+=[substring(ln,k*st,k*st+7) for k in range(n+1)]
add('orastery','orastery.hall-wall','rm-s-decoration',' '.join('M'+' L'.join(f'{x:.1f},{y:.1f}' for x,y in z.coords) for z in dash))
add('orastery','orastery.hall-passage','rm-s-detail','M641,892 L641,904 L627,906 L627,914 L620,927 L608,934 L608,949 L605,949 M598,949 L596,949 L596,934 L584,927 L577,914 L576,906 L562,904 L562,892')
def hull(area,n,o,bow,cabin):
    q=[p for p in P[o][0]]
    add(area,f'{n}.fill',G,'M'+' L'.join(f'{x:g},{y:g}' for x,y in q)+' Z')
    add(area,f'{n}.cabin','rm-s-detail',cabin); add(area,f'{n}.spars','rm-s-decoration',bow)
hull('fishermens-guild','ship.guild','wall-teecb2','M416,1072 L416,1106 M416,951 L416,940','M402,982 L402,975 C402,957 430,957 430,975 L430,1035 C430,1057 402,1057 402,1035 L402,1000')
for n,o,y in(('kususu','wall-t8f550',955),('hohbiba','wall-tf1cfb',1083)):
    hull('ship-pier','ship.'+n,o,f'M1098,{y} L1138,{y} M978,{y} L967,{y}',f'M1008,{y+13} C980,{y+12} 980,{y-14} 1008,{y-14} L1048,{y-14} C1078,{y-12} 1078,{y+12} 1048,{y+13} L1025,{y+13}')
hull('ship-pier','ship.guruna','wall-tb2084','M937,1221 L897,1221 M1057,1221 L1068,1221','M1010,1209 L986,1209 C957,1211 957,1233 986,1235 L1027,1235 C1053,1234 1053,1210 1027,1209')
add('air-travel-agency','agency.fill',G,'M1587,842 L1608,821 L1612,811 L1619,804 L1628,802 L1638,794 L1684,840 L1640,886 L1637,898 L1631,904 L1621,907 L1611,915 L1565,872 L1565,864 Z')
res.append(('air-travel-agency',f'<circle id="agency.kiosk" {L} class="{G} {S}" cx="1725" cy="881" r="13"/>'))
add('air-travel-agency','airship.cabin',S,pd('floor-9')+' Z')
add('mog-plaza','gate.towers',S,'M1527,446 C1527,398 1558,398 1558,446 M1629,446 C1629,398 1660,398 1660,446')
add('mog-plaza','gate.edges','rm-s-decoration','M1504,446 L1506,420 M1683,446 L1685,420')
res.append(('lighthouse',f'<circle id="lighthouse.tower" {L} class="{S}" cx="1456" cy="1881" r="16"/>'))
for k,x in enumerate((1139,1166)): res.append(('blacktea-river',f'<use id="waterfall.{k+1}" data-layer="decorations" href="#rm-waterfall" x="{x-12}" y="633" width="24" height="40"/>'))
s=open('scratch/skeleton.svg').read()
for a,x in res: s=re.sub(rf'(<g id="{a}"[^>]*>\n(?:<(?!/g).*\n)*)(?=</g>)',lambda m:m[1]+x+'\n',s)
open('out/decor.svg','w').write(s)

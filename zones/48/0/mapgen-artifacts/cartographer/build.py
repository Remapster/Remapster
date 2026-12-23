import re
from shapely.geometry import Polygon, box, MultiPolygon
from shapely.ops import unary_union
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
A={}; ids=set()
names={'west-gate':'West Gate','north-gate':'North Gate','bastion':'Bastion','ulthalam-parade':'Ulthalam Parade','flameserpent-square':'Flameserpent Square','hall-of-binding':'Hall of Binding','chocobo-alley':'Chocobo Alley','galeserpent-square':'Galeserpent Square','springserpent-square':'Springserpent Square','passages':'Passages and footbridges'}
for k in names: A[k]={'context':[],'floor-L0':[],'walls-hidden':[],'floor-L1':[],'walls':[]}
fn=[0]; wn=[0]
def fl(a,g,layer='floor-L0'):
    if not hasattr(g,'exterior'):
        if hasattr(g,'geoms'):
            for q in g.geoms: fl(a,q,layer)
        return
    fn[0]+=1
    d=''.join('M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(r.simplify(0.1).coords)[:-1])+' Z' for r in [g.exterior,*g.interiors])
    A[a][layer].append(f'<path id="floor-{fn[0]}" class="rm-f-floor_built" data-layer="{layer}" fill-rule="evenodd" d="{d}"/>'.replace(' fill-rule="evenodd"','' if not g.interiors else ' fill-rule="evenodd"'))
def w(a,tid,pts,layer='walls',cls='rm-s-wall_built',close=False):
    if tid: i='wall-t'+tid
    else: wn[0]+=1; i=f'wall-{wn[0]}'
    assert i not in ids,i
    ids.add(i)
    d='M'+' L'.join(pts.split())+(' Z' if close else '')
    A[a][layer].append(f'<path id="{i}" class="{cls}" data-layer="{layer}" d="{d}"/>')
def h(a,tid,pts): w(a,tid,pts,'walls-hidden')
P=lambda s:Polygon([tuple(map(float,p.split(','))) for p in s.split()])
# ---- gates
nmoat=P('941,736 954,736 954,755 1011,755 1011,877 909,877 909,864 883,864 864,845 928,845 928,858 992,858 992,774 938,774 938,749 941,749')
smoat=Polygon([(y,x) for x,y in nmoat.exterior.coords])
npiers=[box(838,730,851,749),box(890,730,902,749)]; wpiers=[box(730,838,749,851),box(730,890,749,902)]
dbn=box(949,858,971,877); dbw=box(858,949,877,971)
north=P('787,736 851,736 851,730 890,730 890,736 954,736 954,742 992,742 992,736 1030,736 1030,877 909,877 909,864 883,864 864,883 787,806 736,806 736,787 787,787').difference(unary_union([nmoat,*npiers]))
west=P('736,806 787,806 864,883 864,909 877,909 877,1030 736,1030 736,992 742,992 742,954 736,954 736,890 730,890 730,851 736,851').difference(unary_union([smoat,*wpiers]))
fl('north-gate',north.union(box(860,703,881,730))); fl('west-gate',west.union(box(703,860,730,881)))
fl('bastion',P('864,883 883,864 909,864 909,877 1056,877 1056,1018 1018,1018 1018,1056 877,1056 877,909 864,909').union(dbn).union(dbw))
fl('north-gate',P('860,703 881,703 881,667 817,667 817,627 796,627 796,689 860,689'),'context')
fl('west-gate',P('703,860 703,881 689,881 689,945 627,945 627,924 667,924 667,860'),'context')
w('north-gate','ea027','860,703 860,730 851,730 851,749 838,749 838,736 787,736 787,787 736,787 736,838 749,838 749,851 730,851 730,860 703,860')
w('north-gate','863fb','881,703 881,730 890,730 890,749 902,749 902,736 954,736')
w('west-gate','60bc6','703,881 730,881 730,890 749,890 749,902 736,902 736,954')
w('north-gate','ccd28','954,742 992,742 992,736 1030,736 1030,877 1056,877 1056,899')
w('west-gate','e4c6c','742,954 742,992 736,992 736,1030 877,1030 877,1056 899,1056')
w('north-gate','7b5ae','806,736 806,787 883,864')
w('west-gate',None,'736,806 787,806 864,883')
w('north-gate','9ed68','922,749 941,749 941,736')
w('north-gate',None,'954,736 954,755 1011,755 1011,877 971,877')
w('bastion',None,'949,877 909,877 909,864 883,864')
w('north-gate','ebfb2','922,774 992,774 992,858 971,858')
w('north-gate',None,'949,858 928,858 928,845 864,845')
w('west-gate',None,'749,922 749,941 736,941')
w('west-gate','45dc5','736,954 755,954 755,1011 877,1011 877,971')
w('bastion',None,'877,949 877,909 864,909 864,883')
w('west-gate','c3f3d','774,922 774,992 858,992 858,971')
w('west-gate',None,'858,949 858,928 845,928 845,864')
w('north-gate',None,'938,749 938,774',cls='rm-s-water_edge'); w('west-gate',None,'749,938 774,938',cls='rm-s-water_edge')
# drawbridges
w('bastion',None,'949,858 949,877'); w('bastion',None,'971,858 971,877')
w('bastion',None,'858,949 877,949'); w('bastion',None,'858,971 877,971')
w('bastion',None,'949,877 971,877'); w('bastion',None,'877,949 877,971')
h('bastion','6b593','949,877 949,896'); h('bastion','80a32','971,877 971,896')
h('bastion',None,'877,949 896,949'); h('bastion','81da8','877,971 896,971')
fl('bastion',box(949,877,971,896),'floor-L1'); fl('bastion',box(877,949,896,971),'floor-L1')
fl('north-gate',P('823,804 854,835 835,854 804,823'),'floor-L1')
h('north-gate',None,'823,804 804,823'); h('north-gate','ffab0','854,835 835,854')
# bastion inner
w('bastion','51064','1030,896 909,896 909,909 896,909 896,1030')
w('bastion','1956c','991,915 1037,915 1037,1000 998,1000 998,1037 915,1037 915,991')
w('bastion','72fc5','1056,919 1056,1018 1018,1018 1018,1056 919,1056')
# ---- squares: outer floor
B=lambda *q: box(*q)
fl('flameserpent-square',P('1120,646 1158,646 1158,608 1312,608 1312,800 1158,800 1158,762 1120,762'))
w('flameserpent-square','3e444','1257,800 1158,800 1158,762 1120,762 1120,646 1158,646 1158,608 1312,608 1312,800 1277,800')
w('flameserpent-square','2bcce','1288,627 1178,627 1178,666 1139,666 1139,742 1178,742 1178,781 1288,781')
w('flameserpent-square','b3962','1247,762 1293,762 1293,725 1284,725 1284,717 1293,717 1293,691 1284,691 1284,683 1293,683 1293,646 1247,646')
fl('ulthalam-parade',P('1120,864 1453,864 1453,1056 1277,1056 1277,1066 1258,1066 1258,1056 1120,1056').union(B(1453,949,1479,971)))
w('ulthalam-parade','69962','1120,899 1120,864 1257,864')
w('ulthalam-parade','4f87c','1277,864 1453,864 1453,949 1479,949')
w('ulthalam-parade','48a84','1479,971 1453,971 1453,1056 1277,1056 1277,1066 1258,1066 1258,1056 1175,1056')
w('ulthalam-parade','d7bfd','1120,919 1120,1056 1155,1056')
w('ulthalam-parade','0d665','1146,883 1453,883'); w('ulthalam-parade','93ece','1146,1037 1453,1037')
w('ulthalam-parade','40cc7','1186,902 1139,902 1139,1018 1186,1018')
w('ulthalam-parade','1f200','1378,922 1395,922 1395,883'); w('ulthalam-parade',None,'1378,998 1395,998 1395,1037')
w('ulthalam-parade','e9a8b','1453,922 1434,922 1434,934 1453,934'); w('ulthalam-parade','93e5c','1453,998 1434,998 1434,986 1453,986')
fl('ulthalam-parade',P('1479,949 1516,949 1516,1035 1494,1035 1494,971 1479,971'),'context')
# chocobo
hs1=P('934,1171 973,1171 973,1184 964,1184 964,1201 934,1201'); hs2=P('947,1261 986,1261 986,1231 956,1231 956,1248 947,1248')
fl('chocobo-alley',unary_union([B(864,1120,1056,1312),B(854,1155,864,1174),B(854,1258,864,1277)]).difference(hs1.union(hs2)))
C='chocobo-alley'
w(C,'8ec64','919,1120 1056,1120 1056,1155'); w(C,'14f24','1056,1175 1056,1312 1021,1312')
w(C,'c367d','899,1120 864,1120 864,1155 854,1155 854,1174 864,1174 864,1258 854,1258 854,1277 864,1277 864,1312 1001,1312')
w(C,'c88b5','911,1169 883,1169 883,1139 1018,1139 1018,1185')
w(C,'cf002','911,1186 883,1186 883,1284')
w(C,'62968','1037,1147 1037,1246 1009,1246'); w(C,'d751f','1009,1263 1037,1263 1037,1293 902,1293 902,1247')
w(C,'a51e8','961,1158 911,1158 911,1169'); w(C,'52b84','911,1186 911,1216 947,1216 947,1231 986,1231')
w(C,'aafff','959,1274 1009,1274 1009,1263'); w(C,'b9ad0','1009,1246 1009,1216 973,1216 973,1201 934,1201')
w(C,'ba452','928,1171 973,1171 973,1184 964,1184 964,1201'); w(C,'84d2d','934,1201 934,1171')
w(C,'b661f','956,1231 956,1248 947,1248 947,1261 992,1261'); w(C,'de6d1','986,1231 986,1261')
# galeserpent
G='galeserpent-square'; hg=P('1229,1192 1261,1192 1261,1229 1248,1229 1248,1220 1229,1220')
fl(G,unary_union([P('1120,1120 1312,1120 1312,1312 1158,1312 1158,1274 1120,1274'),B(1312,1156,1322,1174),B(1312,1258,1322,1276),B(1205,1312,1227,1327)]).difference(hg))
w(G,'a2ade','1155,1120 1120,1120 1120,1155')
w(G,'93013','1175,1120 1312,1120 1312,1156 1322,1156 1322,1174 1312,1174 1312,1258 1322,1258 1322,1276 1312,1276 1312,1312 1158,1312 1158,1274 1120,1274 1120,1175')
w(G,'5fb19','1146,1139 1246,1139 1246,1165'); w(G,'f0805','1263,1165 1263,1139 1293,1139 1293,1274 1247,1274')
w(G,'714f0','1187,1158 1139,1158 1139,1254 1175,1254 1175,1293 1286,1293')
w(G,'72d81','1246,1165 1216,1165 1216,1229 1229,1229 1229,1192 1261,1192'); w(G,'e9780','1274,1217 1274,1165 1263,1165')
w(G,'8dd54','1261,1184 1261,1229 1248,1229 1248,1220 1229,1220')
# springserpent
S='springserpent-square'
fl(S,unary_union([P('864,1376 1056,1376 1056,1568 902,1568 902,1530 864,1530'),B(854,1412,864,1430),B(900,1366,918,1376),B(1056,1412,1066,1430),B(1056,1514,1066,1532)]))
w(S,'d2622','1001,1376 918,1376 918,1366 900,1366 900,1376 864,1376 864,1412 854,1412 854,1430 864,1430 864,1530 902,1530 902,1568 1056,1568 1056,1532 1066,1532 1066,1514 1056,1514 1056,1430 1066,1430 1066,1412 1056,1412 1056,1376 1021,1376')
w(S,'a2e2d','1030,1395 902,1395 902,1441'); w(S,'060af','883,1403 883,1510 922,1510 922,1549 1018,1549 1018,1501')
w(S,'9725a','991,1414 1037,1414 1037,1541')
# niches under the walkways
h(C,'94ef0','883,1206 871,1206 871,1226 883,1226'); fl(C,B(871,1206,883,1226),'floor-L1')
h(G,None,'1293,1206 1305,1206 1305,1226 1293,1226'); fl(G,B(1293,1206,1305,1226),'floor-L1')
h(S,'e015b','1037,1462 1049,1462 1049,1482 1037,1482'); fl(S,B(1037,1462,1049,1482),'floor-L1')
# small footbridges to the terraces, walls run on under them
for a,b,l1,l2 in [(C,B(883,1169,911,1186),'883,1169 883,1186','911,1169 911,1186'),(C,B(1009,1246,1037,1263),'1009,1246 1009,1263','1037,1246 1037,1263'),(G,B(1246,1139,1263,1165),'1246,1139 1263,1139','1246,1165 1263,1165')]:
    fl(a,b,'floor-L1'); h(a,None,l1); h(a,None,l2)
# ---- tunnels: solid between squares, hidden under the walkways, decks over
T='passages'
def tun(vert,c0,c1,s,o0,o1,e,ids_=(None,None),only0=False):
    f=(lambda a,b:f'{a},{b}') if vert else (lambda a,b:f'{b},{a}')
    bx=(lambda a,b,c,d:B(a,b,c,d)) if vert else (lambda a,b,c,d:B(b,a,d,c))
    if not only0: fl(T,bx(c0,o0,c1,o1))
    for c,i in zip((c0,c1),ids_):
        w(T,i,f(c,o0)+' '+f(c,o1)); h(T,None,f(c,s)+' '+f(c,o0))
        if e: h(T,None,f(c,o1)+' '+f(c,e))
    fl(T,bx(c0,s,c1,o0),'floor-L1')
    if e: fl(T,bx(c0,o1,c1,e),'floor-L1')
    # deck edges on the outer side are the squares' own outer walls
tun(1,949,971,1037,1056,1120,1139,('8af57','55c74')); tun(0,949,971,1037,1056,1120,1139,('c344a','71ae4'))
tun(1,1205,1227,781,800,864,883,('e2343','5770e')); tun(1,1205,1227,1037,1056,1120,1139,('0d2f2','05874'))
tun(0,1205,1227,1037,1056,1120,1139,('30e47','7495b')); tun(1,949,971,1293,1312,1376,1395,('c7a71','cf113'))
tun(1,1205,1227,1293,1312,1327,None,('3fc63',None),only0=True)
# passage to the hall
H='hall-of-binding'
fl(H,unary_union([B(1312,692,1353,716),B(1353,672,1457,736),B(1457,699,1520,708)]))
w(H,'d52df','1312,692 1353,692 1353,672 1457,672 1457,699 1520,699 1520,708 1457,708 1457,736 1353,736 1353,716 1312,716')
w(H,'0f0d6','1404,672 1404,694'); w(H,'6e0d3','1404,714 1404,736')
w(H,'ee398','1457,672 1457,646 1572,646 1572,762 1457,762 1457,736')
fl(H,B(1293,692,1312,716),'floor-L1'); h(H,None,'1293,692 1312,692'); h(H,'ac189','1293,716 1312,716')
# footbridges
def fb(vert,c0,c1,o0,o1,i,j):
    f=(lambda a,b:f'{a},{b}') if vert else (lambda a,b:f'{b},{a}')
    fl(T,B(c0,o0,c1,o1) if vert else B(o0,c0,o1,c1))
    w(T,i,f(c0,o0)+' '+f(c0,o1)); w(T,j,f(c1,o0)+' '+f(c1,o1))
fb(1,899,919,1056,1120,'cc32d','d8858'); fb(0,899,919,1056,1120,'73dd2','f4acb'); fb(1,1257,1277,800,864,'25ccb','e80b6')
fb(1,1155,1175,1056,1120,'c9919','04d73'); fb(0,1155,1175,1056,1120,'ff380','04b28'); fb(1,1001,1021,1312,1376,'d016b','bc9c8')
# deck edges over the ways below stand as lines of their own
cuts=[((949,y),(971,y)) for y in (896,1037,1056,1120,1139,1293,1312,1376,1395)]+[((1205,y),(1227,y)) for y in (781,800,864,883,1037,1056,1120,1139,1293,1312)]
cuts+=[((x,949),(x,971)) for x in (896,1037,1056,1120,1139)]+[((x,1205),(x,1227)) for x in (1037,1056,1120,1139)]+[((1312,692),(1312,716))]
def split(pts):
    parts=[[pts[0]]]; edges=[]
    for a,b in zip(pts,pts[1:]):
        on=[]
        for p,q in cuts:
            k=0 if p[1]==q[1] else 1
            if a[1-k]==b[1-k]==p[1-k] and min(a[k],b[k])<=p[k] and q[k]<=max(a[k],b[k]) and a!=b: on.append((p,q) if a[k]<b[k] else (q,p))
            
        k=0 if a[1]==b[1] else 1
        for p,q in sorted(on,key=lambda c:abs(c[0][k]-a[k])):
            parts[-1].append(p); parts.append([q]); edges.append((p,q))
        parts[-1].append(b)
    return [p for p in parts if len(p)>1 and p[0]!=p[-1]],edges
for a in A:
    new=[]
    for l in A[a]['walls']:
        m=re.search(r'id="([^"]+)".* d="M([^"Z]+)"',l)
        if a=='passages' or not m: new.append(l); continue
        pts=[tuple(map(int,p.split(','))) for p in m[2].split(' L')]
        ps,es=split(pts)
        if not es: new.append(l); continue
        for n,p in enumerate(ps): new.append(f'<path id="{m[1]}{"" if n==0 else "."+str(n+1)}" class="rm-s-wall_built" data-layer="walls" d="M'+' L'.join(f'{x},{y}' for x,y in p)+'"/>')
        for p,q in es: wn[0]+=1; new.append(f'<path id="wall-{wn[0]}" class="rm-s-wall_built" data-layer="walls" d="M{p[0]},{p[1]} L{q[0]},{q[1]}"/>')
    A[a]['walls']=new
out=[head]
for k,n in names.items():
    out.append(f'<g id="{k}" data-name="{n}">'); [out.extend(v) for v in A[k].values()]; out.append('</g>')
open('out/drawing.svg','w').write('\n'.join(out)+'\n</svg>\n')

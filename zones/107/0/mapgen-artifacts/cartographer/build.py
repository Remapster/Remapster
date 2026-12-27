import re,json,sys,os
sys.path.insert(0,os.getcwd())
import numpy as np, shapely
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
from shapely.affinity import scale
import measure
T={}
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]*data-h="([^"]+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
    T[m[1][6:]]=(m[2],[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',m[3])],'Z' in m[3])
pts=lambda s:[tuple(int(v) for v in p.split(',')) for p in s.split()]
t=lambda i:list(T[i][1])
def simp(p,tol):
    return [(round(x),round(y)) for x,y in LineString(p).simplify(tol).coords]
W={}  # area -> elements
def wall(area,id,p,cls='wall',closed=False,h=None,extra=''):
    q=[]
    for a in p:
        if not q or q[-1]!=a: q.append(a)
    if closed and q[0]==q[-1]: q.pop()
    d='M'+' L'.join(f'{x},{y}' for x,y in q)+(' Z' if closed else '')
    hh=f' data-trace="land" data-h="{h or T[id][0]}"' if id in T else ''
    n=('wall-t'+id) if id in T else id
    W.setdefault(area,[]).append(f'<path id="{n}" class="rm-s-{cls}" data-layer="walls"{hh}{extra} d="{d}"/>')
    return q
# --- outer edge, each line in the order of the walk
ne=[(1031,672)]+t('6e546')[::-1]+[(1221,888)]
mw=pts('1221,888 1223,890 1226,890 1228,887 1228,880'); me=pts('1236,880 1236,887 1239,890 1242,890 1244,888 1249,890')
n2=t('23b2a')[::-1]+[(1477,984)]
bw=pts('1477,984 1479,986 1482,986 1484,983 1484,977'); be=pts('1492,977 1492,983 1495,986 1498,986 1500,984 1504,984')
n3=pts('1504,984 1522,986 1530,986 1536,984 1545,978 1549,976 1552,978 1557,983')
c=re.search(r'line="([^"]+)"',os.popen('./mgpy measure.py contour 1370 880 1670 1480 --level -5 --smooth 4 --tol 1 --min-area 200').read())[1].split(' M')[0]
c=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',c)]
i=c.index((1557,983)); j=c.index((1396,1296)); k=c.index((1584,896)); 
coast=simp(c[j:i+1][::-1],1.3)
north=simp(c[i:k],1.3)+pts('1589,899 1594,890 1600,884 1606,876 1614,870')
south=simp(c[:j+1][::-1],1.3)
south=south[:south.index(next(p for p in south if p[1]>1355))]+pts('1393,1356 1386,1362 1373,1362 1362,1364 1353,1368 1345,1370 1335,1368 1328,1364 1319,1365 1312,1370 1304,1376 1300,1384 1299,1394 1301,1404 1298,1412 1302,1420 1300,1434 1296,1444 1298,1451 1291,1461 1280,1470 1262,1477 1246,1482 1218,1484 1208,1493 1198,1508 1184,1514 1172,1528 1160,1536 1150,1545 1138,1541 1130,1531 1129,1516 1120,1504 1110,1491 1098,1481 1086,1473 1068,1474 1048,1476 1034,1482 1016,1500 1002,1506 980,1520 960,1531 938,1522 920,1514 900,1509 890,1513 882,1528 870,1542 866,1558 852,1578 830,1597 816,1606 806,1622 790,1638 775,1647 764,1642 755,1631 751,1604 755,1590 750,1577 740,1568 731,1550 726,1530 716,1520 700,1517 692,1508 690,1494 678,1482 660,1475 645,1474 632,1478 616,1472 608,1456 594,1444 580,1440 562,1446 544,1440 514,1424')
s1=t('88d43'); s1=[(1396,1296)]+s1+[(1256,1261)]
s2=t('91b58'); s2=[(1256,1261)]+s2[:s2.index((536,1160))]+[(540,1161)]
w2=[(540,1143),(554,1145)]+t('9296a')
q=w2.index((663,828)); w2=w2[:q]+[(663,831)]
r=t('65d30'); a=r.index((1015,668)); b=r.index((678,845)); w3=[(1015,672)]+r[a+1:b+1]+[(678,831)]
NA='north-road';
wall('bastok-gates','6e546',ne); wall('bastok-gates','wall-1',mw,'wall_built'); wall('bastok-gates','wall-2',me,'wall_built')
wall('bastok-gates','23b2a',n2); wall('bastok-gates','wall-3',bw,'wall_built'); wall('bastok-gates','wall-4',be,'wall_built')
wall('coast','e6054',n3); wall('coast','wall-5',coast); wall('coast','wall-6',north); wall('coast','wall-7',south)
wall('coast','88d43',s1); wall('vomp-hill','91b58',s2); wall('the-fumaroles','9296a',w2); wall('north-west','65d30',w3)
outer=ne+mw+me+n2+bw+be+n3+coast+s1+s2+w2+w3[::-1]
outer=Polygon(outer); print('outer valid',outer.is_valid, shapely.is_valid_reason(outer))
wall('coast','wall-8',pts('1541,1144 1547,1146 1555,1140 1556,1137 1552,1130 1545,1128 1542,1130 1537,1138'),closed=True)
holes=[]
def ring(area,id,p,**k):
    holes.append(Polygon(wall(area,id,p,closed=True,**k)))
ring('north-west','65d03',[p for p in t('65d03') if p!=(966,950)])
ring('vomp-hill','wall-9',pts('1358,1084 1359,1096 1362,1101 1376,1107 1384,1105 1389,1102 1396,1085 1402,1081 1407,1075 1416,1073 1421,1070 1427,1056 1425,1048 1422,1043 1411,1038 1394,1037 1386,1032 1380,1038 1368,1039 1363,1042 1358,1053 1357,1070 1352,1078'))
ring('coast','9571e',t('9571e')); ring('the-fumaroles','0adb9',t('0adb9'))
# --- Vomp Hill: crests, open at the ramps
S=lambda p:simp(p,1.6)
V='vomp-hill'
wall(V,'9af0b',S(t('75f7a')[::-1][1:]+[(1312,1006)]+t('09618')[::-1]) ,h=T['75f7a'][0]) if 0 else None
top=[(1231,985),(1224,979),(1224,973),(1213,973),(1205,968)]+t('9af0b')+t('71eec')[:-2]+[(1080,1069)]
wall(V,'9af0b',S(top),extra=' data-joined="wall-t03d1b wall-t71eec"')
ring2=[(1080,1083),(1075,1080)]+t('f405c')[3:]+t('a21ee')[::-1]+t('70852')+t('6ebae')+t('09618')+t('75f7a')[1:-2]
wall(V,'a21ee',S(ring2)+pts('1244,979 1241,981 1242,984 1245,987'),extra=' data-joined="wall-tf405c wall-t70852 wall-t6ebae wall-t09618 wall-t75f7a"')
wall(V,'9f4c8',[(1069,1063)]+t('9f4c8'))
wall(V,'d817d',[(1224,973),(1228,969)]+t('d817d')[::-1][1:])
mid=[(1274,1047),(1272,1043)]+t('9aa67')[::-1][2:]+t('b258e')[::-1]+t('332a8')[::-1]+[(1105,1060)]+t('9ac7a')+t('824a4')+t('9ab80')[:-3]+[(1257,1050),(1262,1051)]
wall(V,'9aa67',S(mid),extra=' data-joined="wall-tb258e wall-t332a8 wall-t9ac7a wall-t824a4 wall-t9ab80"')
wall(V,'wall-10',pts('1257,1038 1258,1033 1270,1031 1284,1032 1293,1037'))
crown=[(1189,1097),(1187,1102)]+t('8ff7e')[5:]+t('f321b')[:-3]+[(1206,1098)]
crown=[(1190,1097),(1187,1102)]+t('8ff7e')[5:]+t('f321b')[:-2]+[(1205,1097)]
wall(V,'8ff7e',S(crown),extra=' data-joined="wall-tf321b"')
wall(V,'29c05',pts('1166,1105 1180,1110 1196,1113 1206,1112 1209,1106'))
A='vomp-hill'
se=[(1435,1223)]+t('99048')[1:]+t('a7716')[:-1]+[(1419,1225)]
wall(A,'99048',S(se),extra=' data-joined="wall-ta7716"')
wall(A,'408d1',[(1416,1234)]+t('408d1'))
# --- pits and rocks
g=json.load(open('walkable.geojson'))['features'][0]['geometry']['coordinates'][1:]
F='the-fumaroles'; f,kk,o=measure.heights('land',560,950,750,1160)
n=0; np_=nr=0
for h in sorted(g,key=lambda r:(min(p[1] for p in r),min(p[0] for p in r))):
    P=Polygon(h).buffer(0); x0,y0,x1,y1=P.bounds
    if not(574<x0 and x1<740 and 958<y0 and y1<1160) or P.area<27: continue
    v,u=np.mgrid[0:f.shape[0],0:f.shape[1]]
    X=o[0]+(u+.5)/kk; Y=o[1]+(v+.5)/kk
    hi=(f>-38)&(X>x0)&(X<x1)&(Y>y0)&(Y<y1)
    d=.5/kk
    R=unary_union([box(x-d,y-d,x+d,y+d) for x,y in zip(X[hi],Y[hi])]) if hi.any() else Polygon()
    R=R.intersection(P).buffer(-.8).buffer(.8)
    med=np.nanmedian(f[(X>x0)&(X<x1)&(Y>y0)&(Y<y1)])
    rocks=[q for q in getattr(R,'geoms',[R]) if q.area>(20 if P.area>60 else 12)]
    pit=P.difference(unary_union(rocks).buffer(.01)) if rocks else P
    pit=pit.buffer(-1).buffer(1)
    pit=max(getattr(pit,'geoms',[pit]),key=lambda q:q.area)
    if rocks and pit.area<20: pit=None
    def rnd(q,tol):
        z=[(round(x),round(y)) for x,y in q.exterior.simplify(tol).coords[:-1]]
        w=[]
        for p in z:
            if not w or w[-1]!=p: w.append(p)
        return w
    pp=None
    if pit is not None:
        pp=rnd(pit,.9); n+=1; np_+=1
        ring(F,f'wall-{20+n}',pp,extra=' data-pit="1"')
    for q in rocks:
        z=rnd(q,.8)
        if pp:  # share the pit's points where near
            z=[min(pp,key=lambda a:(a[0]-p[0])**2+(a[1]-p[1])**2) if min((a[0]-p[0])**2+(a[1]-p[1])**2 for a in pp)<=8 else p for p in z]
            z=[p for i,p in enumerate(z) if p not in z[:i]]
            if len(z)<3 or not Polygon(z).is_valid: print('skip rock',q.bounds); continue
        n+=1; nr+=1; ring(F,f'wall-{20+n}',z)
    print([round(v) for v in P.bounds],'pit',pp and len(pp),'rocks',len(rocks),round(med,1))
print('pits',np_,'rocks',nr)
# --- lighthouse
L='morhen-lighthouse'
HO=pts('1585,1262 1584,1266')+t('4b00b')[:-2]+[(1590,1255)]  # F002: open at the arch only
wall(L,'4b00b',HO,'wall_built')
core=pts('1597,1280 1605,1270 1612,1278 1615,1286'); wall(L,'wall-11',core,'wall_built')
holes.append(Polygon(pts('1597,1280 1605,1270 1612,1278 1615,1286 1611,1287 1607,1287 1603,1285')))
house=Polygon(HO)
def d(P):
    out=[]
    for p in getattr(P,'geoms',[P]):
        if p.geom_type!='Polygon' or p.area<4: continue
        for r in [p.exterior,*p.interiors]:
            out.append('M'+' L'.join(f'{x:g},{y:g}' for x,y in list(r.coords)[:-1])+' Z')
    return ' '.join(out)
H=unary_union([h.buffer(0) for h in holes])
field=outer.difference(H).difference(house)
FL=[f'<path id="floor-1" class="rm-f-floor_field" data-layer="floor-L0" fill-rule="evenodd" d="{d(field)}"/>']
W[L].insert(0,f'<path id="floor-2" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{d(house.difference(H))}"/>')
ctx=[('north-gustaberg-east','1015,672 1015,668 1014,664 1007,655 999,650 980,647 980,629 987,631 1011,634 1026,632 1030,637 1031,644 1030,660 1031,672','no'),
('north-gustaberg-west','678,831 678,820 679,806 678,798 674,792 658,794 632,790 632,809 646,810 653,813 663,823 663,831','no'),
('dangruf-wadi','540,1143 535,1141 531,1140 524,1131 516,1116 514,1114 509,1113 506,1119 506,1135 502,1159 498,1167 488,1175 480,1175 469,1173 462,1167 462,1197 469,1205 476,1220 478,1222 482,1223 487,1217 491,1205 496,1199 505,1193 515,1191 525,1170 534,1165 536,1160 540,1161','no'),
('bastok-markets','1228,880 1229,872 1232,865 1236,858 1240,850 1241,844 1249,846 1247,854 1243,862 1238,871 1236,880','yes'),
('bastok-mines','1484,977 1485,969 1488,961 1492,954 1496,946 1497,940 1505,942 1503,950 1499,958 1494,968 1492,977','yes')]
C=[f'<path id="floor-{3+i}" class="rm-f-floor_field" data-layer="context" data-covered="{c}" d="M'+' L'.join(p.split())+' Z"/>' for i,(nme,p,c) in enumerate(ctx)]
names={'land':'South Gustaberg','ways-out':'Ways out','north-west':'North-west','the-fumaroles':'The Fumaroles','bastok-gates':'Bastok gates','vomp-hill':'Vomp Hill','coast':'Coast','morhen-lighthouse':'Morhen Lighthouse'}
W['land']=FL; W['ways-out']=C
s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n'
for k,nme in names.items(): s+=f'<g id="{k}" data-name="{nme}">\n'+'\n'.join(W[k])+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n')

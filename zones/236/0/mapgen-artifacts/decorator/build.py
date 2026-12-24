import re,math
P=lambda pts,close=False:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in pts)+(' Z' if close else '')
G={}
def add(a,id,layer,cls,d,**k):
    ex=''.join(f' {q}="{v}"' for q,v in k.items())
    G.setdefault(a,[]).append(f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{d}"{ex}/>')
def circ(a,id,layer,cls,x,y,r): G.setdefault(a,[]).append(f'<circle id="{id}" data-layer="{layer}" class="{cls}" cx="{x}" cy="{y}" r="{r}"/>')
T='town-floor'
westshore=[(350,1140),(349,1155),(341,1180),(341,1190),(352,1205),(353,1216),(343,1232),(340,1260),(330,1278),(316,1291),(296,1294),(269,1288),(240,1303),(220,1318),(220,1364),(201,1384),(180,1400),(178,1427),(157,1462),(115,1477),(90,1456),(64,1447),(38,1456),(18,1502),(0,1505)]
sw=[(0,1606),(120,1600),(192,1590),(216,1575),(250,1574),(256,1558),(268,1546),(284,1541),(300,1546),(310,1555),(318,1568),(318,1430),(328,1421),(424,1421)]
postw=[(424,1421),(424,1403),(432,1395),(435,1395)]
poste=[(499,1395),(503,1395),(511,1403),(511,1421)]
smid=[(511,1421),(748,1421),(756,1429),(756,1474),(780,1456),(832,1447),(876,1454),(905,1472),(1012,1472),(1012,1432),(1022,1421),(1100,1421),(1100,1382),(1112,1371),(1154,1371),(1178,1395)]
se=[(1382,1395),(1405,1372),(1460,1372),(1460,1447),(1950,1447),(2025,1463),(2048,1469)]
eshore=[(2048,1030),(1984,1035),(1958,1041),(1932,1035),(1908,1011),(1896,1024),(1860,1024),(1840,1012),(1798,1003)]
eb=[(1798,1003),(1750,1053),(1698,1053),(1685,1042),(1664,1064),(1571,1064),(1562,1055)]
cove=[(422,1027),(398,1060),(398,1114),(372,1140),(350,1140)]
under=[(1540,1000),(1500,900),(1300,900),(1275,870),(1240,870),(1190,890),(940,880),(900,920),(790,915),(700,920),(650,960),(600,970),(565,982),(541,1003),(470,1005),(430,1000)]
riv=westshore+sw+postw[1:]+poste+smid[1:]+se+eshore+eb[1:]+under+cove[:-1]
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
fl_=[]
for tag in re.findall(r'<path[^>]*>',open('drawing.svg').read()):
    if 'data-layer="floor-L0"' in tag or 'data-layer="context"' in tag:
        d=re.search(r' d="([^"]*)"',tag)[1]
        rings=[Polygon([tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',r)]).buffer(0) for r in d.split('M')[1:]]
        g=rings[0]
        for r in rings[1:]: g=g.symmetric_difference(r)
        fl_.append(g)
floor=unary_union(fl_).buffer(-1,join_style=2)
wat=unary_union([Polygon(riv).buffer(0),box(1228,1380,1243,1434),box(1229,981,1242,1082),Polygon([(1259,877),(1240,898),(1233,912),(1230,927),(1230,964),(1241,964),(1241,933),(1244,919),(1250,909),(1271,889)]).buffer(1)]).difference(floor)
wat=[g for g in wat.geoms if g.area>30]
wat=' '.join(P(list(r.simplify(0.7).coords)[:-1],1) for g in wat for r in [g.exterior,*g.interiors])
G.setdefault(T,[]).append(f'<path id="water.river" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{wat}"/>')
add(T,'water.pool-north','water','rm-f-water',P([(413,924),(440,899),(465,886),(486,885),(510,909),(462,958),(448,944),(422,944)],1))
add(T,'water.pool-south','water','rm-f-water',P([(546,936),(546,959),(560,974),(549,985),(538,991),(524,995),(501,995),(498,983),(486,980),(477,972),(522,924),(534,936)],1))
D='rm-s-decoration'
def clip(p):
    q=[]
    for a,b in zip(p,p[1:]):
        for lim in (64,1984):
            if (a[0]-lim)*(b[0]-lim)<0:
                y=a[1]+(b[1]-a[1])*(lim-a[0])/(b[0]-a[0]); q.append((lim,y))
        q.append(b)
    return [r for r in [p[0]]+q if 64<=r[0]<=1984]
def land(id,p):
    p=clip(p); add(T,id,'decorations',D,P(p))
land('deco.shore-west',westshore)
land('deco.bank-west',sw+postw[1:])
land('deco.bank-middle',poste+smid[1:])
land('deco.bank-east',se)
land('deco.shore-east',eshore+eb[1:])
land('deco.shore-cove',cove)
land('deco.land-edge-west',[(350,1140),(322,1110),(303,1088),(295,1056),(309,1040),(305,995),(304,960),(310,944),(348,911)])
land('deco.land-edge-north',[(348,911),(350,888),(358,870),(375,858),(395,862),(420,850),(432,828),(452,817),(460,797),(488,770),(515,752),(527,740),(530,720),(532,695),(545,673),(560,666),(580,667),(600,678),(630,664),(642,648),(668,630),(674,608),(682,598),(700,580),(706,550),(712,540),(745,520),(755,500),(768,496),(780,499),(800,518),(812,524),(832,522),(848,514),(856,506),(875,500),(896,486),(930,482),(957,476),(984,491),(1010,484),(1060,485),(1079,488),(1090,491),(1115,511),(1150,511),(1194,534),(1210,526),(1250,522),(1275,506),(1290,499),(1320,498),(1345,508),(1365,540)])
land('deco.land-edge-east',[(1365,540),(1380,554),(1392,585),(1402,610),(1418,617),(1440,627),(1484,623),(1500,628),(1509,665),(1536,680),(1542,702),(1549,723),(1565,726),(1592,744),(1612,743),(1640,733),(1655,734),(1672,748),(1682,773),(1712,790),(1732,806),(1727,830),(1725,855),(1731,875),(1741,893),(1732,910),(1745,935),(1763,960),(1775,984),(1790,992),(1798,1003)])
land('deco.ground-pool',[(348,911),(370,936),(402,936),(413,924),(440,899),(465,886),(486,885)])
land('deco.ground-pool-west',[(413,924),(422,934),(422,944)])
land('deco.ground-yard-west',[(682,598),(736,659)])
land('deco.ground-heaps',[(1079,488),(1079,586),(1060,606)])
land('deco.ground-terraces',[(1365,540),(1280,622),(1280,691)])
land('deco.ground-beligen',[(1542,702),(1486,757),(1459,757),(1459,781)])
land('deco.ground-gate',[(1503,799),(1564,799)])
land('deco.ground-east',[(1567,831),(1676,831),(1676,1032),(1685,1042)])
B='rm-s-building'
gold=f'rm-f-building {B}'; pap=f'rm-f-paper {B}'
O='ore-heaps'
add(O,'heap.small','landmarks',gold,P([(854,644),(852,640),(883,608),(910,608),(910,634),(929,653),(916,666),(876,666)],1))
add(O,'heap.large','landmarks',gold,P([(910,608),(934,583),(1037,583),(1088,634),(1082,646),(1063,646),(1037,672),(948,672),(929,653),(910,634)],1))
def stall(a,id,pts): add(a,id,'landmarks',gold,P(pts,1))
stall('agency-quay','stall.agency-north',[(917,818),(927,811),(932,813),(939,830),(930,838),(924,834)])
stall('agency-quay','stall.agency-south',[(925,853),(937,853),(938,865),(937,878),(925,878),(922,865)])
stall('harbor-way','stall.harbor-1',[(1206,831),(1209,819),(1218,818),(1231,823),(1230,836),(1217,835)])
stall('harbor-way','stall.harbor-2',[(1234,837),(1241,831),(1251,834),(1259,846),(1252,855),(1242,848)])
stall('harbor-way','stall.harbor-3',[(1261,863),(1268,855),(1278,860),(1286,871),(1277,880),(1267,874)])
stall('beligen-square','stall.beligen-west',[(1355,1043),(1376,1022),(1384,1022),(1387,1032),(1365,1054)])
stall('beligen-square','stall.beligen-east',[(1401,1073),(1408,1043),(1415,1040),(1422,1047),(1416,1077)])
stall('back-yard','stores.west',[(1094,750),(1108,750),(1108,762),(1094,762)])
stall('back-yard','stores.east',[(1111,750),(1125,750),(1125,762),(1111,762)])
for a,i,x,y,r in[('steaming-sheep-terrace','fountain.terrace',544,883,13),('beligen-square','fountain.beligen',1459,960,18)]:
    circ(a,i,'landmarks','rm-f-paper '+B,x,y,r+3 if r>15 else r+2)
    circ(a,i+'-water','water-top','rm-f-pond rm-s-water_edge',x,y,r-3)
add('quay','crane-arm','landmarks',B,P([(1145,921),(1145,962)]))
add('quay','crane','landmarks',pap,'M1139,893 L1142,888 L1149,888 L1152,893 L1152,916 L1149,921 L1142,921 L1139,916 Z')
# drawbridge piers and wheels
def pier(id,x0,x1,y0,y1,south):
    m=(x0+x1)/2
    if south: p=[(x0,y0),(x1,y0),(x1,y1-5),(x1-4,y1),(x0+4,y1),(x0,y1-5)]
    else: p=[(x0,y1),(x1,y1),(x1,y0+5),(x1-4,y0),(x0+4,y0),(x0,y0+5)]
    add('drawbridge',id,'landmarks',pap,P(p,1))
pier('pier.north-west',1216,1229,1014,1078,1)
pier('pier.north-inner',1241,1254,1014,1078,1)
pier('pier.north-east',1306,1318,1014,1078,1)
pier('pier.south-west',1216,1229,1351,1408,0)
pier('pier.south-inner',1242,1254,1351,1413,0)
pier('pier.south-east',1306,1318,1351,1413,0)
add('drawbridge','turret.north','landmarks',pap,'M1216,1027 L1204,1037 L1201,1044 L1205,1052 L1216,1055 Z')
add('drawbridge','turret.south','landmarks',pap,'M1216,1374 L1206,1377 L1201,1384 L1201,1395 L1216,1395 Z')
for i,y in(('north',1088),('middle',1215),('south',1346)): 
    x0,x1=(1261,1299) if y==1215 else (1254,1306)
    add('drawbridge','deck.'+i,'decorations',D,P([(x0,y),(x1,y)]))
add('residential-square','long-block','landmarks',pap,P([(1242,1523),(1318,1523),(1318,1536),(1242,1536)],1))
# porches: gold fill, outline open at the door and at the steps' front
def porch(n,cx,cy,r,dirv,door):
    dx,dy=dirv; px,py=-dy,dx
    def pt(t): return (cx+r*(dx*math.sin(t)+px*math.cos(t)), cy+r*(dy*math.sin(t)+py*math.cos(t)))
    ts=[math.pi*k/12 for k in range(13)]
    add('room-316',f'porch.agency-{n}-fill','landmarks','rm-f-building',P([pt(t) for t in ts],1))
    h=door/2
    a=[pt(t) for t in ts[:5]]
    b=[pt(t) for t in ts[8:]]
    add('room-316',f'porch.agency-{n}','landmarks',B,P(a)+' '+P(b))
porch('north',832,817,13,(0,-1),12)
porch('west',781,857,18,(-1,0),12)
porch('east',898,857,11,(1,0),12)
porch('south',832,911,12,(0,1),12)
# stairs
S={}
def st(a,n,lines): add(a,'stairs.'+n,'stairs','rm-s-stair',' '.join(P(l) for l in lines))
def fl(a,n,p0,p1,q0,q1,gap=8.5):
    L=math.dist(p0,p1); k=max(1,int(L//gap)); 
    lerp=lambda a,b,t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
    st(a,n,[[lerp(p0,p1,i/k),lerp(q0,q1,i/k)] for i in range(k+1)])
E_='eastern-terraces'
fl(E_,'terrace-north',(1140,666),(1165,641),(1152,678),(1177,653))
fl(E_,'terrace-side',(1190,691),(1190,704),(1215,691),(1215,704),6)
G[E_].pop(); st(E_,'terrace-side',[[(1190,692),(1215,692)],[(1190,701),(1215,701)]])
fl(E_,'terrace-west',(1190,781),(1203,768),(1203,794),(1216,781))
fl(E_,'terrace-south',(1293,831),(1331,793),(1306,843),(1344,805))
fl(E_,'landing-upper',(1319,882),(1344,857),(1331,895),(1356,870))
fl(E_,'landing-lower',(1331,895),(1356,870),(1344,909),(1369,884))
fl('rye-bridge','rye-north',(472,948),(508,911),(487,962),(521,925))
st('rye-bridge','rye-east',[[(529,995),(529,1016)],[(538,991),(541,1016)],[(545,987),(550,1009)],[(551,983),(560,1001)]])
SS='steaming-sheep-terrace'
fl(SS,'sheep-east',(680,832),(704,856),(666,847),(690,871))
fl(SS,'sheep-south',(589,923),(612,946),(604,910),(627,933))
W='western-piers'
st(W,'piers-upper',[[(x,974),(x,989)] for x in(641,649,657,665)])
fl(W,'piers-lower',(682,958),(704,937),(691,973),(713,951))
H='harbor-way'
st(H,'yard-west',[[(906,y),(925,y)] for y in(718,728,738,748,758,767)])
st(H,'yard-east',[[(1073,y),(1092,y)] for y in(718,728,738,748,758,767)])
st(H,'quay',[[(x,808),(x,832)] for x in(1089,1099,1109,1119,1129,1139)])
st(H,'low-west',[[(x,767),(x,808)] for x in(949,959)])
st(H,'low-east',[[(x,767),(x,808)] for x in(1038,1048)])
st('back-yard','platform',[[(1096,y),(1112,y)] for y in(669,677)])
st('drawbridge','side-square',[[(x,1115),(x,1126)] for x in(1243,1252)])
st('beligen-square','beligen-west',[[(1357,896),(1357,946),(1332,971),(1332,1050)],[(1369,884),(1369,947),(1344,973),(1344,1050)]])
st('beligen-square','beligen-south',[[(1408,1114),(1408,1101),(1421,1088),(1497,1088),(1549,1037),(1562,1037)],[(1421,1114),(1421,1101),(1498,1101),(1549,1050),(1562,1050)]])
st('residential-square','gateway',[[(1259,1489),(1301,1489)],[(1259,1497),(1301,1497)]])
st('room-316','agency-north',[[(825,y),(839,y)] for y in(834,842,850)])
st('room-316','agency-east',[[(x,849),(x,865)] for x in(869,877,885)])
for r,x in((317,746),(320,810)): st(f'room-{r}',f'warehouse-{r}',[[(x,y),(x+10,y)] for y in(725,735,745,754)])
s=re.sub(r'(?m)^<(path|circle|use)[^>]*/>\n','',open('decor.svg').read())
for a,l in G.items():
    l=[q.replace('data-layer="water-top"','data-layer="landmarks"') for q in l]
    s,n=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s); assert n==1,a
open('scratch/base.svg','w').write(s)

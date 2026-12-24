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
add(T,'water.pool-north','water','rm-f-water',P([(413,924),(440,899),(465,886),(486,885),(510,909),(462,958),(448,944),(422,944),(422,934)],1))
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
land('deco.ground-heaps',[(1079,488),(1079,586),(1064,601),(1064,612)])
land('deco.ground-terraces',[(1365,540),(1280,622),(1280,691)])
land('deco.ground-beligen',[(1542,702),(1486,757),(1459,757),(1459,781)])
land('deco.ground-gate',[(1503,799),(1564,799)])
land('deco.ground-east',[(1567,831),(1676,831),(1676,1032),(1685,1042)])
B='rm-s-building'
gold=f'rm-f-building {B}'; pap=f'rm-f-paper {B}'
O='ore-heaps'
def gd(a,id,pts,inner=()): add(a,id,'landmarks',gold,' '.join([P(pts,1)]+[P(l) for l in inner]))
gd(O,'heap.small',[(854,644),(882,612),(912,612),(912,632),(929,653),(916,666),(876,666)])
gd(O,'heap.large',[(912,612),(936,587),(1038,587),(1064,612),(1064,630),(1082,646),(1063,646),(1037,672),(948,672),(929,653),(912,632)])
gd('agency-quay','stall.agency-north',[(916,821),(925,815),(939,833),(930,839)])
gd('agency-quay','stall.agency-south',[(922,854),(940,854),(940,876),(937,879),(925,879),(922,876)])
gd('harbor-way','stall.harbor-1',[(1208,820),(1229,820),(1233,828),(1229,836),(1208,836),(1204,828)])
gd('harbor-way','stall.harbor-2',[(1244,831),(1259,846),(1251,855),(1236,840)])
gd('harbor-way','stall.harbor-3',[(1269,855),(1284,871),(1276,880),(1260,864)])
gd('beligen-square','stall.beligen-west',[(1376,1019),(1389,1032),(1364,1056),(1351,1043)])
gd('beligen-square','stall.beligen-east',[(1406,1040),(1425,1043),(1420,1079),(1400,1077)])
gd('back-yard','stores',[(1092,748),(1125,748),(1125,767),(1092,767)],[[(1109,748),(1109,767)]])
# gold buildings (R-06), one shape each
gd('room-316','building.air-travel-agency',[(797,818),(819,818),(819,808),(845,808),(845,818),(867,818),(888,840),(888,846),(901,846),(901,868),(888,868),(888,876),(868,896),(845,896),(845,905),(820,905),(820,896),(796,896),(784,884),(784,876),(764,869),(764,846),(784,839),(784,831)],
 [[(819,818),(845,818)],[(888,846),(888,868)],[(845,896),(820,896)],[(784,876),(784,839)]])
gd('room-317','building.warehouse-2',[(748,693),(760,693),(760,697),(777,697),(777,693),(792,693),(792,767),(772,767),(772,763),(764,763),(764,767),(748,767)])
gd('room-320','building.warehouse-1',[(808,693),(821,693),(821,697),(837,697),(837,693),(853,693),(853,767),(836,767),(836,763),(828,763),(828,767),(808,767)])
gd('room-318','building.steaming-sheep',[(525,793),(576,742),(594,742),(644,792),(644,800),(628,816),(624,816),(618,811),(612,813),(597,831),(603,840),(583,860),(579,860),(525,806)])
gd('room-319','building.galvins',[(654,860),(668,860),(680,872),(680,883),(672,892),(684,904),(684,913),(673,924),(660,924),(648,912),(641,920),(628,920),(616,908),(616,898)])
gd('room-321','building.terrace-middle',[(1234,696),(1246,696),(1288,738),(1288,749),(1277,760),(1269,760),(1257,748),(1245,760),(1232,760),(1224,752),(1224,738),(1232,730),(1232,724),(1224,716),(1224,706)])
gd('room-322','building.terrace-north',[(1191,598),(1252,598),(1261,607),(1261,618),(1252,627),(1236,627),(1236,644),(1228,652),(1216,652),(1208,644),(1208,627),(1193,627),(1184,618),(1184,605)])
gd('room-323','building.terrace-east',[(1362,711),(1377,711),(1384,718),(1384,780),(1376,788),(1363,788),(1355,780),(1355,760),(1336,760),(1328,752),(1328,744),(1340,732),(1355,732),(1355,718)])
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
# stairs
S={}
def st(a,n,lines):
    out=[lines[0]]
    for p,q in zip(lines,lines[1:]):
        g=min(math.dist(u,v) for u,v in zip(p,q)); m=max(1,math.ceil((g-0.5)/6)) if len(p)==len(q) else 1
        out+=[[(u[0]+(v[0]-u[0])*t/m,u[1]+(v[1]-u[1])*t/m) for u,v in zip(p,q)] for t in range(1,m+1)]
    lines=out
    add(a,'stairs.'+n,'stairs','rm-s-stair',' '.join(P(l) for l in lines))
def fl(a,n,p0,p1,q0,q1,gap=5):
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
s=re.sub(r'(?m)^<(path|circle|use)[^>]*/>\n','',open('decor.svg').read())
for a,l in G.items():
    l=[q.replace('data-layer="water-top"','data-layer="landmarks"') for q in l]
    s,n=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s); assert n==1,a
css=open('style/tokens.css').read().strip()
s=re.sub(r'(<style id="rm-tokens">).*?(</style>)',lambda m:m[1]+'\n'+css+'\n'+m[2],s,flags=re.S)
open('out/decor.svg','w').write(s)

import re,math
src=open('out/decor.svg').read()
# start from the empty groups each time
src=re.sub(r'(<g id="[^"]+" data-name="[^"]+">).*?(</g>)',r'\1\n\2',src,flags=re.S)
G={}
n={}
def add(g,s): G.setdefault(g,[]).append(s)
def nid(p): n[p]=n.get(p,0)+1; return f'{p}-{n[p]}'
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
P=lambda pts:'M'+' L'.join(f'{f(x)},{f(y)}' for x,y in pts)
def st(g,*lines):
    for l in lines: add(g,f'<path id="{nid("stair")}" data-layer="stairs" class="rm-s-stair" d="{P(l)}"/>')
def shape(g,i,pts,fill='rm-f-paper',layer='landmarks',stroke='rm-s-building',inner=()):
    d=P(pts)+' Z'
    add(g,f'<path id="{i}" data-layer="{layer}" class="{fill} {stroke}" d="{d}"/>')
    for k,l in enumerate(inner): add(g,f'<path id="{i}.line{k+1}" data-layer="{layer}" class="{stroke}" d="{P(l)}"/>')
M=lambda pts:[(2304-x,y) for x,y in pts]
def diag(S,D): return ((S+D)/2,(S-D)/2)   # S=x+y, D=x-y
def frange(a,b,s):
    while a<=b: yield a; a+=s
# houses
H=[('count-caffaules-manor','manor.house',[(160,745),(225,745),(225,736),(268,736),(268,812),(225,812),(225,800),(160,800)]),
('pikemans-way','house.pikeman-north-back',[(543,747),(537,741),(553,725),(594,766),(578,782),(571,775)]),
('pikemans-way','house.pikeman-north',[(517,773),(549,741),(577,769),(545,802)]),
('pikemans-way','house.pikeman-west',[(430,848),(500,848),(500,888),(430,888)]),
('pikemans-way','house.taumila',[(668,1062),(712,1062),(712,1131),(668,1131)]),
('pikemans-way','house.pikeman-south',[(734,1062),(775,1062),(775,1131),(734,1131)]),
('tanners-guild','house.guild-south',[(556,1033),(518,1071),(557,1110),(595,1072)]),
('watchdog-alley','house.watchdog-north',[(760,712),(801,712),(801,781),(760,781)]),
('watchdog-alley','house.watchdog-northeast',[(840,802),(889,753),(911,775),(862,824)]),
('watchdog-alley','house.watchdog-east',[(883,855),(955,855),(955,897),(883,897)]),
('lion-square','house.tavern',[(1388,721),(1430,679),(1437,686),(1471,652),(1491,672),(1472,692),(1466,698),(1475,707),(1424,758),(1415,749)]),
('squire-alley','house.helbort',[(1352,872),(1434,872),(1434,914),(1352,914)]),
('squire-alley','house.rosel',[(1364,944),(1434,944),(1434,988),(1364,988)]),
('squire-alley','house.squire-northeast',[(1625,884),(1674,835),(1703,864),(1654,913)]),
('squire-alley','house.squire-east',[(1664,935),(1734,935),(1734,973),(1664,973)]),
('squire-alley','house.squire-southeast-back',[(1675,1025),(1678,1022),(1694,1038),(1651,1081),(1635,1065),(1643,1057)]),
('squire-alley','house.squire-southeast',[(1617,1031),(1649,1063),(1681,1031),(1649,999)])]
# open lines that end on the street wall
R={'manor.house':[(244,736),(225,736),(225,745),(160,745),(160,800),(225,800),(225,812),(244,812)],
'house.pikeman-north':[(517,773),(549,741),(577,769),(545,802)],
'house.pikeman-west':[(500,848),(430,848),(430,888),(500,888)],
'house.taumila':[(668,1062),(668,1131),(712,1131),(712,1062)],
'house.pikeman-south':[(734,1062),(734,1131),(775,1131),(775,1062)],
'house.watchdog-north':[(760,781),(760,712),(801,712),(801,781)],
'house.watchdog-northeast':[(840,802),(889,753),(911,775),(862,824)],
'house.watchdog-east':[(883,855),(955,855),(955,897),(883,897)],
'house.tavern':[(1415,749),(1388,721),(1430,679),(1437,686),(1471,652),(1491,672),(1472,692)],
'house.helbort':[(1434,872),(1352,872),(1352,914),(1434,914)],
'house.rosel':[(1434,944),(1364,944),(1364,988),(1434,988)],
'house.squire-northeast':[(1625,884),(1674,835),(1703,864),(1654,913)],
'house.squire-east':[(1664,935),(1734,935),(1734,973),(1664,973)],
'house.squire-southeast':[(1617,1031),(1649,1063),(1681,1031),(1649,999)],
'house.pikeman-north-back':[(543,747),(537,741),(553,725),(594,766),(578,782),(571,775)],
'house.squire-southeast-back':[(1675,1025),(1678,1022),(1694,1038),(1651,1081),(1635,1065),(1643,1057)]}
for g,i,p in H:
    if i in R: add(g,f'<path id="{i}" data-layer="landmarks" class="rm-s-building" d="{P(R[i])}"/>')
    else: shape(g,i,p)
# fountain: a basin with water round a pedestal
dm=lambda c,r:[(c[0],c[1]-r),(c[0]+r,c[1]),(c[0],c[1]+r),(c[0]-r,c[1])]
c=(1536,806)
shape('lion-square','fountain',dm(c,17))
add('lion-square',f'<path id="fountain.basin" data-layer="landmarks" class="rm-f-pond rm-s-water_edge" d="{P(dm(c,12))} Z"/>')
shape('lion-square','fountain.pedestal',dm(c,6))
# tents
g='rm-f-building'
shape('victory-square','tent.west',[(1042,1090),(1081,1090),(1081,1108),(1042,1108)],g,inner=[[(1042,1099),(1081,1099)]])
shape('victory-square','tent.east',[(1223,1090),(1262,1090),(1262,1108),(1223,1108)],g,inner=[[(1223,1099),(1262,1099)]])
shape('west-street','tent.west-street',[(914,1066),(935,1087),(923,1099),(902,1078)],g,inner=[[(908,1072),(929,1093)]])
shape('east-street','tent.east-street',[(1372,1082),(1393,1061),(1405,1073),(1384,1094)],g,inner=[[(1378,1088),(1399,1067)]])
# hanging cages
for i,(p) in enumerate([[(788,800),(800,800),(800,812),(788,812)],[(833,821),(842,830),(833,839),(824,830)],[(852,864),(864,864),(864,876),(852,876)]]):
    shape('watchdog-alley',f'cage.{i+1}',p,layer='decorations',stroke='rm-s-decoration',inner=[[p[0],p[2]],[p[1],p[3]]])
# statue plinths at the north gate
for i,p in (('west',[(1107,941),(1123,941),(1123,957),(1107,957)]),('east',[(1181,941),(1197,941),(1197,957),(1181,957)])):
    shape('victory-square',f'plinth.{i}',p,layer='decorations',stroke='rm-s-decoration')
# --- stairs
st('count-caffaules-manor',*[[(x,765),(x,784)] for x in (272,277,282)])
st('pikemans-way',*[[(x,756),(x,793)] for x in range(386,411,6)])
st('pikemans-way',*[[(551,y),(562,y)] for y in range(841,870,5)])
for y in (896,901,906): st('pikemans-way',[(513,y),(524,y)],[(537,y),(549,y)])
for x in (656,661,666): st('pikemans-way',[(x,1014 if x<664 else 1014),(x,1024)],[(x,1037),(x,1048)])
for y in range(966,997,5): st('pikemans-way',[(653,y),(666,y)],[(666,y),(678,y)])
st('tanners-guild',*[[(526-4*i,999+4*i),(533-4*i,1006+4*i)] for i in range(4)],*[[(529-4*i,1011+4*i),(535.5-4*i,1017.5+4*i)] for i in range(3)])
st('garden',*[[(x,884),(x,908)] for x in (693,698,703)])
st('garden',*[[(660,y),(671,y)] for y in range(810,832,5)])
st('garden',*[[(x,833),(x,844)] for x in range(676,716,6)])
st('watchdog-alley',*[[(717,y),(742,y)] for y in (822,827,849,854,859,864)])
for y in (906,911,916,921): st('watchdog-alley',[(845,y),(857,y)],[(870,y),(883,y)])
for i in range(6):
    a=(820+3.5*i,960-3.5*i); st('watchdog-alley',[a,(a[0]+6,a[1]+6)],[(a[0]+19,a[1]+19),(a[0]+25,a[1]+25)])
for S in frange(1876,1932,7): st('west-street',[diag(S,-243),diag(S,-205)],[diag(S,-171),diag(S,-142)])
for D in frange(378,420,7): st('east-street',[diag(2446,D),diag(2479,D)],[diag(2512,D),diag(2547,D)])
for D in frange(602,651,7): st('squire-alley',[diag(2292,D),diag(2326,D)],[diag(2358,D),diag(2393,D)])
for D in frange(809,830,7): st('lion-square',[diag(2292,D),diag(2321,D)],[diag(2359,D),diag(2393,D)])
for S in frange(2241,2262,7): st('lion-square',[diag(S,654),diag(S,780)])
for x in (1500,1505,1510,1537,1542,1547): st('squire-alley',[(x,1025),(x,1036)],[(x,1048),(x,1062)])
st('squire-alley',*[[(1601,y),(1612,y)] for y in range(848,869,5)])
for d in (4,9,14,19,24):
    p=[(1126,1036-d),(1062,1036-d),(1062-d,1036),(1062-d,1062),(1036,1088-d),(1024,1088-d)]
    st('victory-square',p,M(p))
for k in (0,4):
    p=[(1088+k,1216),(1088+k,1178+k),(1114+k/2,1178+k),(1125+k/2,1175+k),(1137+k/3,1165+k)]
    st('victory-square',p+M(p)[::-1])
    p=[(1089+k,1293),(1089+k,1329-k),(1113+k/2,1329-k),(1139,1343-k)]
    st('south-court',p+M(p)[::-1])
def off(pts,d):
    segs=[]
    for a,b in zip(pts,pts[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); nx,ny=-(b[1]-a[1])/L*d,(b[0]-a[0])/L*d
        segs.append(((a[0]+nx,a[1]+ny),(b[0]+nx,b[1]+ny)))
    o=[segs[0][0]]
    for (a,b),(c,e) in zip(segs,segs[1:]):
        r=(b[0]-a[0],b[1]-a[1]);s=(e[0]-c[0],e[1]-c[1]);t=((c[0]-a[0])*s[1]-(c[1]-a[1])*s[0])/(r[0]*s[1]-r[1]*s[0])
        o.append((a[0]+t*r[0],a[1]+t*r[1]))
    return o+[segs[-1][1]]
for d in (4,8,12):
    p=off([(770,1147),(786,1166),(822,1166),(896,1243),(896,1275),(914,1292)],d); st('westgate',p); st('eastgate',M(p))
for S in frange(1904,1967,7):
    p=[diag(S,-254),diag(S,-267)]; st('west-rampart',p); st('east-rampart',M(p))
for x in (950,955,960,965): p=[(x,1202),(x,1212)]; st('west-rampart',p); st('east-rampart',M(p))
st('east-rampart',*[[(x,1072),(x,1082)] for x in (1492,1497,1502,1507,1512)])
# --- bushes in the planters
def bush(g,*c):
    for x,y in c: add(g,f'<circle id="{nid("bush")}" data-layer="decorations" class="rm-f-tree" cx="{x}" cy="{y}" r="3"/>')
bush('count-caffaules-manor',(274,754),(274,760),(274,790),(274,796))
bush('pikemans-way',(467,799),(480,805),(490,815),(493,826),(589,954),(597,962),(606,971))
# --- trees
def tree(g,x,y,s=1,m=0):
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
    add(g,f'<use id="{nid("tree")}" data-layer="decorations" href="#rm-tree" x="{f(x-22*s)}" y="{f(y-50*s)}" width="{f(44*s)}" height="{f(52*s)}"{t}/>')
tree('count-caffaules-manor',330,742,.95);tree('count-caffaules-manor',296,846);tree('count-caffaules-manor',333,850,.92,1)
tree('pikemans-way',522,947,.95)
tree('garden',622,920);tree('garden',667,926,.92,1)
tree('lion-square',1590,720);tree('lion-square',1650,773,.95,1);tree('lion-square',1566,864,.92)
tree('residential-way',1643,608,.95)
tree('victory-square',1053,1201,.9);tree('victory-square',1251,1201,.9,1)
tree('south-court',1084,1404);tree('south-court',1220,1404,1,1)
for g,l in G.items():
    a=f'(<g id="{g}" data-name="[^"]+">\n)'
    assert re.search(a,src),g
    src=re.sub(a,lambda m:m.group(1)+'\n'.join(l)+'\n',src)
open('out/decor.svg','w').write(src)

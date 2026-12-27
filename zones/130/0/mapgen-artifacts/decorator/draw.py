import math,re,json
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
C=(1024,990.5);CY=991.4
rot=lambda a:(lambda p:(C[0]+(p[0]-C[0])*math.cos(a)-(p[1]-C[1])*math.sin(a),C[1]+(p[0]-C[0])*math.sin(a)+(p[1]-C[1])*math.cos(a)))
mir=lambda p:(2048-p[0],p[1])
def refl(p):  # over the 18 degree axis of the east group
    a=math.radians(36);x,y=p[0]-C[0],p[1]-CY
    return (C[0]+x*math.cos(a)+y*math.sin(a),CY+x*math.sin(a)-y*math.cos(a))
E=lambda p:p
NE=rot(math.radians(-72)); W=mir; NW=lambda p:mir(NE(p))
groups={'east':E,'north-east':NE,'west':W,'north-west':NW}
out={}
def add(g,s): out.setdefault(g,[]).append(s)
r=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
def path(pts,close=False): return 'M'+' L'.join(f'{r(x)} {r(y)}' for x,y in pts)+(' Z' if close else '')
lerp=lambda a,b,t:(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
def stair(g,i,lines,f=E):
    for k,(a,b) in enumerate(lines):
        add(g,f'<path id="stair-{i}-{k+1}" data-layer="stairs" class="rm-s-stair" d="{path([f(a),f(b)])}"/>')
def disc(g,i,p,R,inner=None):
    x,y=map(round,p)
    s=f'<circle id="{i}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="{R}"/>'
    add(g,s)
    if inner: add(g,f'<circle id="{i}-in" data-layer="landmarks" class="rm-s-decoration" cx="{x}" cy="{y}" r="{inner}"/>')
A=[((x,956-(x-1326)*.1),(x,966)) for x in (1327,1331.5,1336)]
B=[((1315.6,y),(1326,y)) for y in (968,972,976,980)]
top,bot=((1328,1083),(1345,1088)),((1324,1096),(1341,1102))
M=[(lerp(*top,t),lerp(*bot,t)) for t in (.03,.27,.51,.75,.99)]
for g,f in groups.items():
    stair(g,g+'-a',A,f);stair(g,g+'-b',B,f);stair(g,g+'-c',M,f)
    stair(g,g+'-d',[(refl(a),refl(b)) for a,b in A],f);stair(g,g+'-e',[(refl(a),refl(b)) for a,b in B],f)
    for n,p,R,i in (('main',(1376.5,995.5),6,2),('court',(1326.5,940),3.5,None),('end',(1372,933),3.5,None)):
        disc(g,f'plinth-{g}-{n}-1',f(p),R,i);disc(g,f'plinth-{g}-{n}-2',f(refl(p)),R,i)
    disc(g,f'plinth-{g}-middle',f((1388,1110)),3.5)
def isect(p,d,w):
    # point where the ray p+d*t meets the line through w
    (x1,y1),(x2,y2)=w; dx,dy=x2-x1,y2-y1
    t=((x1-p[0])*dy-(y1-p[1])*dx)/(d[0]*dy-d[1]*dx); return (p[0]+d[0]*t,p[1]+d[1]*t)
def across(ps,d,w1,w2): return [(isect(p,d,w1),isect(p,d,w2)) for p in ps]
d1=(.915,.40)
S={'south':[
 ('a',across([(895,y) for y in (1288.5,1292.5,1296.5,1300.5)],d1,((891,1284),(881,1306)),((898,1288),(891,1302)))),
 ('b',across([(901,y) for y in (1287,1291,1295)],d1,((898,1288),(891,1302)),((908,1280),(902,1296)))),
 ('c',across([(981,y) for y in (1308,1312,1316,1320)],(1,.12),((978,1295),(975,1319)),((987,1310),(984,1333)))),
 ('d',across([(991,y) for y in (1313,1317,1321,1325)],(1,.08),((987,1310),(984,1333)),((999,1306),(997,1326)))),],
 'room-526':[
 ('e',across([(938,1124),(936.2,1127.6),(934.4,1131.2)],(.86,.5),((938,1111),(928,1124)),((950,1119),(942,1133)))),
 ('f',[((947.5,1138.2),(943,1148.5)),((951.7,1140.1),(947.3,1150.6)),((956,1142),(951.5,1152.5))])]}
for g,l in S.items():
    for n,ls in l: stair(g,'south-'+n+'-w',ls);stair(g,'south-'+n+'-e',ls,mir)
for n,p,R,i in (('terrace',(938,1338),6,2),('court',(918,1307),3.5,None),('west-end',(873,1315),3.5,None),('north-end',(892,1273),3,None)):
    disc('south',f'plinth-south-{n}-w',p,R,i);disc('south',f'plinth-south-{n}-e',mir(p),R,i)
disc('south','plinth-south-front',(1024,1369),6,2)
for n,p in (('a',(910,1117)),('b',(918,1156))):
    disc('room-526',f'plinth-forecourt-{n}-w',p,3.5);disc('room-526',f'plinth-forecourt-{n}-e',mir(p),3.5)
for x in (1009,1039): disc('room-524',f'plinth-hall-{x}',(x,1474),3.5)
# teleport towers: north one, turned by 72 degrees
R=lambda a:rot(math.radians(a))
for g,n,a in (('room-533','north',0),('room-532','north-east',72),('room-531','south-east',144),('room-535','south-west',216),('room-534','north-west',288)):
    f=R(a); q=lambda s:re.sub(r'(-?[\d.]+) (-?[\d.]+)',lambda m:'%d %d'%tuple(round(v) for v in f((float(m[1]),float(m[2])))),s)
    head='M1024 450 C1048 450 1065 477 1065 504 C1065 522 1058 534 1050 544 '
    neck='C1042 556 1041 580 1036 597 '
    left='C1007 580 1006 556 998 544 C990 534 983 522 983 504 C983 477 1000 450 1024 450'
    fill=head+neck+'L1029 595 L1029 580 L1033 570 L1033 548 L1015 548 L1015 570 L1019 580 L1019 595 L1012 597 '+left+' Z'
    add(g,f'<path id="tower-{n}" data-layer="landmarks" class="rm-s-building" d="{q("M1012 597 "+left+" C1048 450 1065 477 1065 504 C1065 522 1058 534 1050 544 C1042 556 1041 580 1036 597")}"/>')
    add(g,f'<path id="tower-{n}-base" data-layer="landmarks" class="rm-s-decoration" d="{q("M998 544 C1003 547 1009 548 1015 548 M1033 548 C1039 548 1045 547 1050 544")}"/>')
# Hall of the Gods
o='1008 1500 C1003 1500 1000 1502 1000 1507 L999 1538 C994 1548 993 1553 993 1562 L992 1600 C992 1622 997 1633 1010 1633 L1038 1633 C1051 1633 1056 1622 1056 1600 L1055 1562 C1055 1553 1054 1548 1049 1538 L1048 1507 C1048 1502 1045 1500 1040 1500'
add('room-524',f'<path id="hall" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M{o} L1028 1500 M1020 1500 L1008 1500"/>'.replace('rm-f-paper ',''))
add('room-524','<path id="hall-roof" data-layer="landmarks" class="rm-s-decoration" d="M1000 1511 L1015 1511 M1033 1511 L1048 1511"/>')
# the shrine's dome
add('ring','<path id="dome" data-layer="landmarks" class="rm-s-building" d="'+path([(1024+94*math.cos(math.radians(a)),992+94*math.sin(math.radians(a))) for a in [101.04]+list(range(106,435,6))+[438.96]])+'"/>')
rib='M958 925 C972 938 982 945 990 953 C995 957 1002 961 1006 966 L1001 973 C994 968 990 960 990 953'
rib2='M933 1015 C948 1013 960 1008 972 1004 C981 998 990 995 998 996 L998 1004 C989 1006 980 1006 972 1004'
flip=lambda s:re.sub(r'(\d+) (\d+)',lambda m:f'{2048-int(m[1])} {m[2]}',s)
add('ring','<circle id="dome-top" data-layer="landmarks" class="rm-s-decoration" cx="1024" cy="990" r="17"/>')
for n,s in (('nw',rib),('w',rib2),('ne',flip(rib)),('e',flip(rib2))): add('ring',f'<path id="dome-rib-{n}" data-layer="landmarks" class="rm-s-decoration" d="{s}"/>')
add('ring','<path id="dome-seam" data-layer="landmarks" class="rm-s-decoration" d="M1024 990 L1024 1044"/>')
s=open('decor.svg').read()
for g,l in out.items():
    s,n=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m[1]+'\n'.join(l)+'\n',s); assert n==1,g
open('out/decor.svg','w').write(s)

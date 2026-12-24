import re,math,json
from shapely.geometry import Polygon,LineString,box,Point
from shapely.ops import unary_union
D=open('drawing.svg').read()
P={}
geo=[];lines=[]
for m in re.finditer(r'<path id="([^"]+)" class="([^"]+)" data-layer="([^"]+)"[^>]*? d="([^"]+)"',D):
    i,c,l,d=m.groups()
    subs=[[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',s)] for s in d.split('M') if s.strip()]
    P[i]=subs[0]
    for s in subs:
        if l.startswith('floor') or l in('context','interiors'): geo.append(Polygon(s).buffer(0))
        if len(s)>1: lines.append(LineString(s))
S=json.load(open('style/stencils.json'))
out={};n=[0]
def add(a,x): out.setdefault(a,[]).append(x)
def pth(pts,z=True): return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in pts)+(' Z' if z else '')
w=lambda k:P['wall-%d'%k]
r=lambda k:P['wall-%d'%k][::-1]
# river
river=w(5)+w(6)+w(4)+r(3)+r(9)+r(2)+r(8)+r(7)+r(1)
add('rafeloux-river',f'<path id="water.river" data-layer="water" class="rm-f-water" d="{pth(river)}"/>')
# sea
isl=[[(282,1268),(290,1262),(299,1270),(302,1279),(305,1282),(304,1286),(292,1282)],[(401,1313),(414,1319),(420,1323),(423,1329),(420,1334),(414,1336),(405,1332),(403,1322)]]
NORTH=[(0,0),(604,0),(598,150),(590,280)]
SOUTH=[(1672,1850),(1680,1940),(1674,2048),(0,2048)]
sea=NORTH+w(62)+r(46)+w(63)+SOUTH
d=' '.join([pth(sea),pth(w(64)[:-1])]+[pth(i) for i in isl])
add('coast',f'<path id="water.sea" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{d}"/>')
for k,i in enumerate(isl): add('coast',f'<path id="islet-{k+1}" data-layer="decorations" data-unreached="1" class="rm-s-decoration" d="{pth(i)}"/>')
seaP=Polygon(sea).buffer(0)
# ravine and bridge
add('ravine',f'<path id="ravine-ground" data-layer="decorations" class="rm-f-rock" d="{pth(list(Polygon(P["floor-19"]).buffer(-.4,join_style=2).simplify(.5).exterior.coords)[:-1])}"/>')
A=(1221,1091);B=(1275,1121);L=math.dist(A,B);ux,uy=(B[0]-A[0])/L,(B[1]-A[1])/L
def q(t,s): return (round(A[0]+ux*t-uy*s,1),round(A[1]+uy*t+ux*s,1))
f=lambda pts,z='':'M'+' L'.join('%g,%g'%p for p in pts)+z
add('ravine',f'<path id="bridge.deck" data-layer="decorations" class="rm-f-paper" d="{f([q(0,-4),q(L,-4),q(L,4),q(0,4)]," Z")}"/>')
add('ravine',f'<path id="bridge.ropes" data-layer="decorations" class="rm-s-building" d="{f([q(-8,-4),q(L+8,-4)])} {f([q(-8,4),q(L+8,4)])}"/>')
add('ravine',f'<path id="bridge.planks" data-layer="decorations" class="rm-s-detail" d="{" ".join(f([q(t,-4),q(t,4)]) for t in (0,7,11,15,22,30,38,42,48,52,57,61))}"/>')
add('cascade-edellaine','<use id="waterfall" data-layer="decorations" href="#rm-waterfall" x="759" y="550" width="24" height="40"/>')
# lookout
add('beach','<path id="lookout" data-layer="landmarks" class="rm-f-paper rm-s-building" d="M1524,1479 L1530,1474 L1535,1480 L1529,1485 Z"/>')
add('beach','<path id="lookout.ladder" data-layer="landmarks" class="rm-s-building" d="M1533,1477 L1536,1475"/>')
# stencils
fl=unary_union(geo); ln=unary_union(lines); riv=Polygon(river).buffer(0)
labels=[box(*b) for b in json.load(open('scratch/keep.json'))]
hard=unary_union([fl.buffer(4),ln.buffer(4),riv,seaP.buffer(4)]+[b.buffer(4) for b in labels])
used=[];drop=[]
def st(area,kind,x,y,k,mir,okf,reach):
    sw,sh=S[kind]['size_px'];ax,ay=S[kind]['anchor_px']
    best=None
    for dx in range(-reach,reach+1,3):
        for dy in range(-reach,reach+1,3):
            c=dx*dx+dy*dy
            if best and c>=best[0]: continue
            if okf(x+dx,y+dy,sw*k,sh*k): best=(c,x+dx,y+dy)
    if not best: drop.append((kind,x,y));return
    _,x,y=best;W,H=sw*k,sh*k;X,Y=x-ax*k,y-ay*k;n[0]+=1
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if mir else ''
    add(area,f'<use id="{kind}-{n[0]}" data-layer="decorations" href="#rm-{kind}" x="{X:.1f}" y="{Y:.1f}" width="{W:.1f}" height="{H:.1f}"{t}/>')
    used.append((kind,x,y))
def okhill(x,y,W,H):
    if any(math.dist((x,y),(a,b))<(20 if k=='hill' and W<60 else 34) for k,a,b in used): return False
    return not Polygon([(x-W/2,y),(x-W/4,y-H/2),(x,y-H),(x+W/4,y-H/2),(x+W/2,y)]).intersects(hard)
def oktree(x,y,W,H):
    if any(k in('conifer',) and (abs(a-x)<28 and abs(b-y)<34) for k,a,b in used): return False
    if ln.distance(LineString([(x,y),(x,y-8)]))<5 : return False
    t=Polygon([(x-W*.36,y-9),(x,y-H),(x+W*.36,y-9)])
    if t.intersects(brid): return False
    return t.intersection(ln).length<TOL and fl.contains(Point(x,y))
brid=box(1218,1086,1280,1128).union(box(1518,1466,1542,1488))
big=[(685,553),(707,687),(785,742),(775,808),(575,775),(635,855),(1055,510),(1010,720),(1500,932),(1480,780),(780,1115),(918,1503),(1485,1193),(1445,1140),(910,1220),(1360,1492),(1075,1375)]
sm=[(1012,532),(1046,548),(640,592),(605,610),(645,633),(573,668),(545,697),(787,626),(760,640),(760,712),(670,728),(700,765),(835,692),(845,718),(893,757),(610,766),(800,780),(825,800),(830,842),(550,852),(600,897),(620,923),(800,885),(775,900),(835,912),(910,918),(1035,480),(980,512),(1110,556),(1090,578),(1213,593),(1250,626),(1190,636),(1220,655),(1255,675),(1280,695),(1320,705),(1183,716),(1220,716),(1040,742),(1278,783),(1490,727),(1460,743),(1397,812),(1055,820),(1195,832),(1170,848),(1500,890),(1440,900),(1535,910),(1460,965),(1385,946),(1200,957),(1230,957),(1060,995),(1100,995),(1085,1025),(1180,995),(1165,1010),(1210,1033),(1510,1033),(1490,1045),(1335,1037),(610,945),(635,968),(655,987),(690,1020),(730,1022),(700,1045),(735,1065),(825,1023),(805,1047),(835,1068),(830,1150),(865,1168),(825,1200),(935,1248),(985,1292),(960,1318),(805,1322),(915,1357),(890,1385),(1045,1360),(1025,1440),(885,1515),(1075,1097),(1100,1115),(1325,1122),(1355,1145),(1340,1165),(1345,1070),(1355,1085),(1420,1165),(1465,1165),(1520,1215),(1085,1172),(1140,1163),(1110,1185),(1150,1215),(1175,1228),(1215,1245),(1055,1232),(1218,1288),(1195,1303),(1215,1345),(1505,1303),(1408,1384),(1425,1405),(1180,1452),(1165,1465),(1180,1490),(1265,1492),(1378,1465)]
for j,(x,y) in enumerate(big):
    k=(.9,1,.95)[j%3]; st('coast','mountain',x,y+round(66*k),k,j%2,okhill,33)
for j,(x,y) in enumerate(sm):
    k=(1.1,1,1.05,.95)[j%4]; st('coast','hill',x,y+round(32*k),k,(j*7//3)%2,okhill,24)
trees={'sacrarium-valley':[(857,558)],'river-valley':[(902,714),(942,736)],'woods':[(952,808),(912,862)],
'home-valley':[(703,968),(746,990),(885,1092),(905,1072),(980,1065),(998,1078),(947,1096),(1017,1144),(984,1192)],
'bridge-valley':[(1120,824),(1103,957),(1140,968),(1160,936)],'east-valley':[(1272,897),(1288,906),(1328,852),(1305,1012),(1290,1036)],
'hut-valley':[(1158,1364),(1172,1400),(1268,1377),(1248,1392),(1302,1362),(1320,1368),(1348,1333),(1358,1378),(1342,1398),(1281,1429),(1319,1424),(1337,1444),(1227,1440)],'beach':[(1492,1448),(1510,1455)]}
j=0
for a,l in trees.items():
    for x,y in l:
        m=len(drop)
        for TOL in ((.1,14) if a in('beach','sacrarium-valley') else (.1,5)):
            del drop[m:]
            st(a,'conifer',x,y,(.95,1.05,.9,1)[j%4],j%2,oktree,24 if TOL<1 else 15)
            if len(drop)==m: break
        j+=1
T=open('decor.svg').read()
for a,xs in out.items():
    T,c=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m.group(1)+'\n'.join(xs)+'\n',T); assert c==1,a
open('out/decor.svg','w').write(T)
print(len(used),'placed; dropped',drop)

"""Builds out/decor.svg: water, crag, roads, hills, trees."""
import re, math, random, json
from shapely.geometry import LineString, Point, Polygon, MultiLineString, box
from shapely.ops import unary_union, polygonize
random.seed(7)
src=open('decor.svg').read(); draw=open('drawing.svg').read()
walls=[];floors=[]
for t in re.findall(r'<path\b[^>]*>',draw):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',t)); subs=[]
    for sp in a['d'].split('M')[1:]:
        p=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',sp)]
        if 'Z' in sp and p[0]!=p[-1]: p.append(p[0])
        subs.append(p)
    if a['data-layer']=='walls': walls+=[LineString(p) for p in subs if len(p)>1]
    elif a['id']=='floor-1':
        P=[Polygon(p).buffer(0) for p in subs if len(p)>3]; f=P[0]
        P.sort(key=lambda q:-q.area); f=P[0]
        for q in P[1:]: f=f.symmetric_difference(q)
        floor=f
W=unary_union(walls)
out={}
def add(g,s): out.setdefault(g,[]).append(s)
def d(pts,close=True): return 'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in pts)+(' Z' if close else '')
def smooth(pts):  # closed, through midpoints
    n=len(pts); m=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2); s=m(pts[-1],pts[0])
    r=f'M{s[0]:g},{s[1]:g}'
    for i in range(n):
        q=m(pts[i],pts[(i+1)%n]); r+=f' Q{pts[i][0]:g},{pts[i][1]:g} {q[0]:g},{q[1]:g}'
    return r+' Z'
# ---- water
lake=[(1006,892),(1010,884),(1016,879),(1026,878),(1038,878),(1048,876),(1060,879),(1070,886),(1075,896),(1070,904),(1064,911),(1054,914),(1044,916),(1043,928),(1038,936),(1032,943),(1023,946),(1014,941),(1007,932),(1006,916),(1004,906)]
def blob(cx,cy,rx,ry): return [(round(cx+rx*k*math.cos(a)),round(cy+ry*k*math.sin(a))) for i in range(8) for a in [i*math.pi/4+.2] for k in [1.06+.05*(i%3==0)]]
ponds={'the-ephemere':lake,'pond-west':blob(976,881,10,9),'pond-l10':blob(1487,1328,10,11),'pond-k11':blob(1360,1425,10,9)}
WAT=[]
holes=[Polygon(p) for p in re.search(r'<path id="floor-1"[^>]*? d="([^"]+)"',draw).group(1).split('M')[1:] for p in [[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',p)]] if len(p)>3]
for k,p in ponds.items():
    P=Polygon(p); h=min((h for h in holes if h.contains(P.centroid) or h.distance(P.centroid)<3),key=lambda h:h.area)
    assert h.area<3*P.area,(k,h.area,P.area)
    WAT.append(h); f=d(list(h.exterior.coords)[:-1])
    e=h.buffer(-1); e=d(list(e.exterior.coords)[:-1])
    add('ground',f'<path id="water.{k}" data-layer="water" class="rm-f-pond" d="{f}"/>')
    add('ground',f'<path id="water.{k}.edge" data-layer="water" class="rm-s-water_edge" d="{e}"/>')
# ---- roads (centre lines read from the texture at 1:1, +300,+330)
R=[[(228,197),(228,230),(235,250),(258,265),(272,290),(292,300),(292,335),(300,352),(322,363),(325,400),(324,455),(320,478),(297,492),(292,510),(292,548),(293,572),(308,586),(322,605),(345,614),(400,615),(418,625),(422,650),(428,668),(448,680),(453,700),(456,728),(468,742),(500,744),(570,743),(580,755),(592,769),(630,776),(643,790),(652,805),(690,806),(790,806),(802,815),(812,832),(830,838),(900,839),(963,838),(1110,837),(1122,846),(1124,870),(1122,918),(1108,931),(1095,940),(1091,970),(1085,990),(1063,1005),(1055,1022),(1040,1029),(990,1030),(940,1033),(930,1050),(918,1061),(880,1064),(868,1075),(866,1105),(855,1124),(815,1129),(806,1140),(803,1157)],
[(292,548),(230,549),(180,549),(166,558),(164,580),(163,650),(170,672),(195,679)],
[(964,838),(965,780),(960,725),(938,705),(932,690),(933,660),(945,647),(960,637),(970,620),(1000,615),(1050,612),(1060,602),(1064,588),(1085,581),(1115,578),(1127,565),(1130,553),(1150,550),(1175,551),(1188,560),(1195,575),(1215,582),(1285,581)]]
RL=unary_union([LineString([(x+300,y+330) for x,y in r]) for r in R])
rp=RL.buffer(3.5,join_style=1).simplify(.6)
polys=[rp] if rp.geom_type=='Polygon' else list(rp.geoms)
dd=' '.join(d(list(r.coords)[:-1]) for p in polys for r in [p.exterior,*p.interiors])
add('ground',f'<path id="roads" data-layer="decorations" class="rm-f-road" fill-rule="evenodd" d="{dd}"/>')
# ---- crag
q=[(1360,987),(1344,988),(1330,986),(1318,982),(1308,974),(1299,971),(1292,973),(1292,981),(1297,989),(1303,998),(1307,1011),(1308,1026),(1307,1040)]
arm=[(1408,1033),(1424,1036),(1444,1034),(1458,1039),(1472,1037),(1484,1040)]
left=q; bl=[(x,2080-y) for x,y in q[-2::-1]]
br=[(2720-x,2080-y) for x,y in q[1:-1]]; tr=[(2720-x,y) for x,y in q[-2:0:-1]]
body=left+bl+br[:-1]+[(1413,1046)]+[(x,2080-y) for x,y in arm[1:]]+arm[-2:0:-1]+[(1413,1034)]+tr[1:]
CB=Polygon(body).buffer(0)
C='crag-of-holla'
def lm(id,dstr,f='rm-f-paper',s='rm-s-building'): add(C,f'<path id="{id}" data-layer="landmarks" class="{f} {s}" d="{dstr}"/>')
lm('crag.body',d(body))
# inner lines of the crag seen from above
ICON=[(0,-37),(-4,-29),(-5,-20),(-10,-20),(-12,-13),(-7,-9),(-15,-1),(-22,6),(-27,6),(-34,-9),(-38,4),(-33,14),(-35,21),(-42,19),(-45,36),(-34,32),(-6,32),(0,41),(6,32),(34,32),(45,36),(42,19),(35,21),(33,14),(38,4),(34,-9),(27,6),(22,6),(15,-1),(7,-9),(12,-13),(10,-20),(5,-20),(4,-29)]
add(C,f'<path id="crag.icon" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="{d([(1360+x,1040+y) for x,y in ICON])}"/>')
add(C,'<path id="crag.icon.lines" data-layer="landmarks" class="rm-s-decoration" d="M1334,1046 L1333,1056 L1329,1065 M1386,1046 L1387,1056 L1391,1065"/>')
for n,x,y,dx,dy in [('north',1360,976,0,-1),('west',1296,1040,-1,0),('south',1360,1104,0,1)]:
    e=16; hw=4
    if dy: r=[(x-hw,y),(x-hw,y+dy*e),(x+hw,y+dy*e),(x+hw,y)]
    else: r=[(x,y-hw),(x+dx*e,y-hw),(x+dx*e,y+hw),(x,y+hw)]
    add(C,f'<path id="telepoint.{n}.way" data-layer="landmarks" class="rm-f-paper rm-s-decoration" d="{d(r)}"/>')
    add(C,f'<circle id="telepoint.{n}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="7"/>')
for i,(x,y) in enumerate([(1426,1025),(1448,1025),(1467,1025),(1426,1055),(1448,1055),(1467,1055)]):
    add(C,f'<circle id="crag.post-{i+1}" data-layer="landmarks" class="rm-f-paper rm-s-decoration" cx="{x}" cy="{y}" r="2"/>')
sh=re.search(r'id="wall-tdf24a"[^>]*? d="([^"]+)"',draw).group(1)
lm('crag.shard',sh+('' if 'Z' in sh else ' Z'))
add(C,'<path id="crag.shard.lines" data-layer="landmarks" class="rm-s-decoration" d="M1532,1067 L1540,1062 M1555,1090 L1561,1084"/>')
# ---- stencils
def sten(g,kind,id,x,y,size,anchor,k=1,flip=False):
    w,h=size; ax,ay=anchor
    s=f'<use id="{id}" data-layer="decorations" href="#rm-{kind}" x="{x-ax*k:.1f}" y="{y-ay*k:.1f}" width="{w*k:.1f}" height="{h*k:.1f}"'
    if flip: s+=f' transform="translate({2*x:g} 0) scale(-1 1)"'
    add(g,s+'/>')
rocks=[p for p in polygonize(unary_union([W.simplify(0)])) if p.area>500 and p.difference(floor.buffer(1)).area>.8*p.area]
print('rocks',[tuple(map(round,p.bounds)) for p in rocks])
tops=[(530,930),(875,915),(915,932),(955,955),(890,972),(965,990),(895,1005),(1165,817),(1125,852),(1190,852),(1157,882),(1120,890),(1130,922),(1122,950),(1040,1005),(1045,1050),(1090,1035),(1170,1037),(1150,1065),(1192,1075),(1090,1080),(1170,1110),(1145,1197),(1205,1225),(1155,1232),(1295,1225),(1365,1195),(1350,1232),(1190,1262),(1135,1282),(1245,1277),(1345,1261),(1087,1332),(1042,1357),(1075,1370)]
# each hill goes to the nearest free place in a rock
RU=unary_union([r.buffer(-2) for r in rocks]); put=[]
def hbox(x,y): return Polygon([(x-15,y),(x,y-31),(x+15,y)])
for i,(x,y) in enumerate(tops):
    y+=30; best=None
    for dx in range(-40,41,4):
        for dy in range(-44,41,4):
            X,Y=x+dx,y+dy
            if any(abs(X-a)<27 and abs(Y-b)<20 for a,b in put): continue
            if not RU.contains(hbox(X,Y)): continue
            c=math.hypot(dx,dy)
            if best is None or c<best[0]: best=(c,X,Y)
    if best: put.append(best[1:])
    else: print('no room for hill',x,y)
put+=[(510,484),(457,526)]
for i,(x,y) in enumerate(sorted(put,key=lambda p:p[1])):
    sten('inner-rocks','hill',f'hill-{i+1}',x,y,(36,34),(18,32),[1,.94,1.06][i%3],i%2==1)
T=[(553,635),(613,667),(646,650),(578,690),(638,700),(662,685),(681,717),(702,712),(614,770),(648,817),(586,825),(501,867),(620,862),
(671,935),(698,925),(718,940),(646,984),(682,999),(702,1005),(744,991),(732,1065),(511,1067),(530,1087),(561,1112),(582,1127),(605,1122),(672,1245),(711,1255),(661,1320),(688,1300),(850,1115),(871,1132),(863,1400),(886,1410),(901,1355),
(897,887),(917,857),(953,927),(1145,760),(1171,732),(1191,750),(1173,795),(1192,810),(1217,790),(1127,1017),(1146,1020),(1172,1025),(914,1095),(941,1085),(961,1102),(992,1135),(900,1155),(921,1175),(944,1172),(1076,1185),(1101,1202),(1173,1200),(1217,1207),(1237,1222),(1261,1205),(1234,1160),
(1409,650),(1389,670),(1442,735),(1496,890),(1519,905),(1550,890),(1574,907),(1461,922),(1484,940),(1598,950),
(1433,1340),(1472,1315),(1492,1307),(1458,1367),(1514,1385),(1534,1355),(1172,1390),(1191,1382),(1218,1390),(1150,1435),(1193,1445),(1216,1450),(1237,1435),(1268,1417),(1289,1410),(1320,1417)]
try: keep=[box(*b) for b in json.load(open('scratch/keepout.json'))]
except FileNotFoundError: keep=[]
hard=unary_union([W.buffer(2),RL.buffer(5),*[w.buffer(4) for w in WAT],CB.buffer(8),*[k.buffer(4) for k in keep]])
def tshape(x,y): return Polygon([(x-14,y-13),(x,y-52),(x+14,y-13),(x+2,y),(x-2,y)])
done=[]; drop=0
for x,y in T:
    best=None
    for dx in range(-30,31,3):
        for dy in range(-30,31,3):
            X,Y=x+dx,y+dy
            if any(math.hypot(X-a,(Y-b)*.8)<30 or (abs(X-a)<17 and abs(Y-b)<50) for a,b in done): continue
            s=tshape(X,Y)
            if s.intersects(hard) or not floor.contains(Point(X,Y)): continue
            c=math.hypot(dx,dy)
            if best is None or c<best[0]: best=(c,X,Y)
    if best: done.append(best[1:])
    else: drop+=1; print('tree dropped',x,y)
for i,(x,y) in enumerate(sorted(done,key=lambda p:p[1])):
    sten('ground','conifer',f'tree-{i+1}',x,y,(32,56),(16,54),random.choice([.92,1,1.07,.95]),random.random()<.5)
print(len(done),'trees',len(put),'hills')
for g,l in out.items():
    src,n=re.subn(rf'(<g id="{g}"[^>]*>\n)',lambda m:m.group(1)+'\n'.join(l)+'\n',src); assert n==1,g
open('out/decor.svg','w').write(src)

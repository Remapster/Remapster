from shapely.prepared import prep
import re,math,subprocess,random
from shapely.geometry import *
from shapely.ops import unary_union
from shapely import wkt
src=open('drawing.svg').read()
els={}
for t in re.findall(r'<path[^>]*>',src):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',t)); els[a['id']]=a
def rings(d):
    out=[]
    for s in re.findall(r'M[^M]*',d):
        p=[(float(x),float(y)) for x,y in re.findall(r'(-?[\d.]+)[, ](-?[\d.]+)',s)]
        out.append((p,'Z' in s))
    return out
wat={i:Polygon(rings(els[i]['d'])[0][0]).buffer(0) for i in ['wall-%d'%n for n in (3,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21)]}
wat['wall-5']=Polygon([(1036,1520),(1038,1519),(1044,1522),(1044,1543),(1046,1545),(1057,1546),(1053,1555),(1046,1562),(1037,1556),(1033,1545),(1036,1541)])
wat['wall-6']=Polygon([(1260,1456),(1262,1455),(1268,1458),(1267,1479),(1275,1483),(1274,1491),(1266,1497),(1258,1492),(1255,1483),(1260,1478)])
fl=[Polygon(p) for p,_ in rings(els['floor-1']['d'])]
outer=max(fl,key=lambda p:p.area)
holes=[p for p in fl if p is not outer]
floor=outer
for h in holes: floor=floor.difference(h.buffer(0))
ponds=[h for h in holes if h.contains(Point(657,785)) or h.contains(Point(1297,1169))]
print('ponds',len(ponds),[p.bounds for p in ponds])
lines=[]
for i,a in els.items():
    if i.startswith(('wall','ledge')):
        for p,z in rings(a['d']):
            lines.append(LineString(p+[p[0]] if z else p))
walls=unary_union(lines)
water=unary_union(list(wat.values())+ponds)
def dstr(poly,nd=0):
    f=lambda r:'M'+' L'.join('%g,%g'%(round(x,nd),round(y,nd)) for x,y in list(r.coords)[:-1])+'Z'
    return ' '.join([f(poly.exterior)]+[f(r) for r in poly.interiors])
G={k:[] for k in('forest','exits','outpost','lakes','caves')}
def add(g,s): G[g].append(s)
for i,p in wat.items():
    n='lake' if i=='wall-3' else 'river-'+i[5:]
    add('lakes',f'<path id="water.{n}" class="rm-f-water" data-layer="water" d="{dstr(p)}"/>')
for n,p in zip(['a','b'],ponds):
    nm='maidens-spring' if p.centroid.x<900 else 'pond-east'
    add('lakes',f'<path id="water.{nm}" class="rm-f-pond" data-layer="water" d="{dstr(p)}"/>')
    add('lakes',f'<path id="edge.{nm}" class="rm-s-water_edge" data-layer="water" d="{dstr(p)}"/>')
# trail, from the texture
main=[(1444,592),(1404,592),(1396,600),(1392,612),(1393,640),(1386,652),(1364,657),(1340,656),(1332,664),(1326,678),(1314,688),(1302,692),(1296,702),(1294,714),(1284,720),(1262,719),(1240,721),(1233,730),(1231,746),(1232,770),(1231,800),(1236,812),(1252,818),(1262,830),(1262,846),(1264,866),(1272,878),(1290,882),(1296,892),(1296,912),(1297,944),(1296,962),(1286,974),(1256,976),(1240,978),(1232,990),(1228,1000),(1216,1006),(1200,1008.5),(1080,1008),(1072,1000),(1070,984),(1060,977),(1030,976),(1016,970),(1008,960),(1006,950),(996,944),(930,944),(916,932),(910,918),(896,912),(836,912),(820,920),(816,934),(816,1024),(820,1036),(838,1042),(848,1052),(848,1088),(852,1102),(872,1104),(880,1116),(880,1184),(872,1196),(830,1200),(820,1210),(816,1226),(800,1234),(788,1242),(784,1256),(784,1284),(776,1294),(758,1300),(752,1312),(752,1350),(744,1358),(664,1360)]
br=[(1297,944),(1350,944),(1360,934),(1364,918),(1376,912),(1402,912)]
road=unary_union([LineString(main).buffer(3.5),LineString(br).buffer(3.5)]).simplify(0.5)
road=road.difference(water.buffer(2.6))
road=max(road.geoms,key=lambda g:g.area) if road.geom_type=='MultiPolygon' and False else road
parts=[g for g in getattr(road,'geoms',[road]) if g.area>30]
print('road parts',len(parts))
for k,g in enumerate(parts,1):
    add('forest',f'<path id="trail-{k}" class="rm-f-road" data-layer="decorations" d="{dstr(g)}"/>')
# fallen logs over the river
logs=[((1004.5,1355),(1014.6,1358.5)),((1031,1451),(1029,1462)),((1038,1515),(1048,1519)),((1068.6,778.5),(1078,783)),((1101,842.5),(1111,847)),((1161,875.6),(1156,886)),((1160,1159),(1160,1172)),((1163.5,1110.5),(1175,1117)),((1180,1193),(1176,1204)),((1195,1008),(1209,1010)),((1245,1354),(1239,1364)),((1262.5,1386),(1273,1392))]
for k,(a,b) in enumerate(logs,1):
    L=math.dist(a,b);ux,uy=(b[0]-a[0])/L,(b[1]-a[1])/L
    a=(a[0]-ux*2,a[1]-uy*2);b=(b[0]+ux*2,b[1]+uy*2);w=1.9
    q=[(a[0]-uy*w,a[1]+ux*w),(b[0]-uy*w,b[1]+ux*w),(b[0]+uy*w,b[1]-ux*w),(a[0]+uy*w,a[1]-ux*w)]
    add('lakes',f'<path id="log-{k}" class="rm-f-tree" data-layer="decorations" d="{dstr(Polygon(q),1)}"/>')
# mushrooms, texture tile positions
for k,(x,y,r) in enumerate([(1390,801,3),(1380,811,3.5),(1393,808,3.5),(1390,824,5),(1409,824,3),(1364,836,4),(1380,836,2),(1412,836,2),(1431,836,4),(1435,852,3),(1368,824,2),(1403,808,2)],1):
    add('forest',f'<circle id="mushroom-{k}" class="rm-f-rock" data-layer="decorations" cx="{x}" cy="{y}" r="{r}"/>')
    add('forest',f'<circle id="mushroom-{k}-rim" class="rm-s-decoration" data-layer="decorations" cx="{x}" cy="{y}" r="{r}"/>')
# outpost
add('outpost','<rect id="outpost-house" class="rm-f-paper" data-layer="landmarks" x="1100" y="1040" width="9" height="5"/>')
add('outpost','<path id="outpost-ridge" class="rm-s-decoration" data-layer="landmarks" d="M1101,1042.5 L1108,1042.5"/>')
add('outpost','<rect id="outpost-watchtower" class="rm-s-decoration" data-layer="landmarks" x="1115" y="1029" width="5" height="5"/>')
add('forest','<path id="knoll-1" class="rm-s-decoration" data-layer="decorations" d="M1147,1060 L1152,1051 L1157,1060"/>')
# posts to Davoi
for k,(x,y) in enumerate([(x,y) for y in (1509,1520,1528,1535,1544,1553) for x in (859,868)],1):
    add('exits',f'<circle id="davoi-post-{k}" class="rm-f-tree" data-layer="decorations" cx="{x}" cy="{y}" r="1.8"/>')
# stencils
S=dict(conifer=(32,56,16,54),hill=(36,34,18,32),mountain=(120,80,60,78),rock=(28,20,14,18),crystal=(20,32,10,30))
random.seed(104)
def use(g,kind,n,x,y,s=1,m=False):
    w,h,ax,ay=[v*s for v in S[kind]]
    t=f' transform="translate({2*x:g} 0) scale(-1 1)"' if m else ''
    add(g,f'<use id="{n}" href="#rm-{kind}" data-layer="decorations" x="{x-ax:.1f}" y="{y-ay:.1f}" width="{w:.1f}" height="{h:.1f}"{t}/>')
def bb(kind,x,y,s,pad=0):
    w,h,ax,ay=[v*s for v in S[kind]]
    return box(x-ax-pad,y-ay-pad,x-ax+w+pad,y-ay+h+pad)
taken=[]
def place(kind,pts,region,pre,sep,R,g='forest',extra=None,pad=2):
    k=0;miss=[]
    region=prep(region);wb=prep(walls.buffer(1));ex=prep(extra) if extra is not None else None
    todo=[(p,0) for p in pts]
    while todo:
        (cx,cy),t=todo.pop(0)
        s=.9 if t else random.choice([.9,.95,1,1.05]) if kind=='conifer' else .9 ; h=S[kind][1]*s; best=None
        for dx in range(-R,R+1,3):
            for dy in range(-R,R+1,3):
                c=dx*dx+dy*dy
                if best and c>=best[0]: continue
                x=cx+dx;y=cy+h*.47+dy;b=bb(kind,x,y,s,pad)
                if kind=='conifer':
                    w=32*s; b=unary_union([box(x-5,y-4,x+5,y+3),Polygon([(x-w/2,y-10),(x+w/2,y-10),(x+3,y-54*s),(x-3,y-54*s)])]).convex_hull.buffer(pad)
                if kind=='hill': b=Polygon([(x-18*s,y+2*s),(x+18*s,y+2*s),(x,y-32*s)]).buffer(1)
                if kind=='conifer' and any(abs(x-t[0])<27 and abs(y-t[1])<50 for t in taken if t[2]!=24): continue
                if not region.contains(b) or wb.intersects(b): continue
                if extra is not None and ex.intersects(b): continue
                if any(math.dist((x,y),t[:2])<max(sep,t[2]) for t in taken if t[2]!=24): continue
                c=dx*dx+dy*dy
                if best is None or c<best[0]: best=(c,x,y,s)
        if best:
            k+=1;_,x,y,s=best;taken.append((x,y,sep)); use(g,kind,f'{pre}-{k}',round(x),round(y),s,random.random()<.4)
        elif not t: todo.append(((cx,cy),1))
        else: miss.append((cx,cy))
    print(pre,k,'of',len(pts),'left out',miss)
void=outer.buffer(3000).difference(floor.buffer(0)).difference(water)
hillreg=unary_union([h for h in holes if h.area>300 and not h.intersects(unary_union(ponds)) ]).difference(water.buffer(1)).difference(box(1310,748,1456,784))
voidhills=hillreg.union(void).difference(box(1310,748,1456,787))
use('forest','mountain','peak-1',953,1080,.95)
taken.append((945,1080,0))
M=box(898,1008,1010,1080)
place('hill',[(872,985),(945,985),(1015,1020),(1030,1045),(905,990),(985,1090),(1000,1000)],hillreg,'hill-c',30,14,extra=M.buffer(-8),pad=0)
place('hill',[(1008,800),(970,825),(1012,835),(935,860),(975,885),(1045,862)],hillreg,'hill-w',30,14,pad=0)
place('hill',[(1190,645),(1240,645),(1218,672),(1185,700),(1152,800),(1185,818),(1150,832),(1215,865),(1215,890),(1247,922),(1085,930),(1118,955)],voidhills,'hill-n',28,22,pad=0)
place('hill',[(1372,705),(1340,740),(1300,762),(1335,775),(1378,765),(1432,770),(1316,835),(1343,862),(1475,865),(1475,815)],voidhills,'hill-e',30,22,pad=0)
place('hill',[(1215,1152),(1258,1185),(1250,1215),(1300,1245),(1345,1250),(1400,1185),(1395,1215),(1375,1245),(1375,1275)],voidhills,'hill-s',30,22,pad=0)
taken=[]
keep=unary_union([road.buffer(2),water.buffer(2),box(1085,1015,1130,1062)]+[LineString(l).buffer(5) for l in logs]+[Point(x,y).buffer(8) for x,y in [(1390,815),(1364,836),(1431,840),(1409,824),(1380,836)]])
island=Polygon(rings(els['floor-5']['d'])[0][0])
use('lakes','conifer','tree-island',1055,684,1)
for k,(x,y,s) in enumerate([(927,616,.9),(939,625,.9),(929,705,.9),(1127,637,.9)],1): use('lakes','rock',f'rock-{k}',x,y+6,s)
for k,(x,y) in enumerate([(1532,866),(1506,889),(1318,1218),(1281,1290)],1): use('forest','crystal',f'crystal-{k}',x,y,.95)
taken+= [(927,616,24),(939,625,24),(929,711,24),(1127,643,24),(1532,866,24),(1506,889,24),(1318,1218,24),(1281,1290,24)]
T=[(905,648),(922,668),(929,735),(957,745),(982,757),(949,777),(1049,773),(1047,575),(1073,580),(759,800),(773,848),(777,880),(800,862),(886,853),(833,880),(878,880),(916,893),(808,912),(858,930),(943,925),(1002,926),(905,945),(838,950),(1030,945),(990,965),(797,985),
(1114,600),(1158,670),(1130,745),(1183,748),(1200,730),(1206,768),(1095,768),(1114,792),(1218,815),(1235,840),(1270,797),(1262,745),(1238,695),(1273,690),(1314,713),(1307,660),(1303,610),(1277,585),(1252,595),(1428,555),(1409,570),(1411,625),(1469,595),(1420,855),(1536,840),(1316,887),(1281,910),(1329,920),(1384,935),(1198,930),(1222,962),(1312,963),(1127,905),(1095,890),(1125,850),(1150,982),(1260,998),
(833,1012),(817,1055),(875,1083),(805,1125),(860,1125),(846,1145),(910,1125),(936,1140),(762,1140),(706,1150),(740,1185),(858,1172),(896,1178),(812,1175),(960,1200),(782,1210),(848,1215),(932,1204),(1015,1222),(991,1250),(808,1250),(767,1262),(697,1275),(730,1312),(782,1310),(977,1310),(1000,1290),(676,1333),(712,1330),(650,1368),(725,1385),(762,1368),(687,1395),(1025,1103),(1095,1103),(1073,1128),(1062,1070),
(928,1345),(912,1405),(985,1420),(1030,1425),(1053,1450),(985,1465),(1010,1485),
(1258,1120),(1410,1135),(1440,1130),(1443,1157),(1430,1240),(1410,1255),(1259,1280),(1297,1290),(1326,1300),(1297,1330),(1338,1325),(1362,1320),(1398,1305),(1262,1335),(1316,1362),(1242,1405),(1298,1398)]
place('conifer',T,unary_union([floor.buffer(0.5),]),'tree',30,21,extra=keep,pad=1)
s=open('decor.svg').read()
for g,L in G.items():
    s=re.sub(rf'(<g id="{g}"[^>]*>\n)',lambda m:m.group(1)+''.join('  '+x+'\n' for x in L),s)
open('out/decor.svg','w').write(s)

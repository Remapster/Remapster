# builds out/decor.svg from the empty one placed in decor.svg
import json,re,random
from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import unary_union
random.seed(291)
src=open('scratch/empty.svg').read(); dr=open('drawing.svg').read()
G={k:[] for k in re.findall(r'<g id="([^"]+)"',src)}
W={m[0]:[tuple(map(float,p.split(','))) for p in m[1].split()] for m in re.findall(r'<polyline id="([^"]+)"[^>]*points="([^"]+)"',dr)}
def d(pts): return 'M'+' L'.join(f'{round(x)} {round(y)}' for x,y in pts)+' Z'
def chain(ids):
    o=[]
    for i in ids:
        for p in W[f'wall-{i}']:
            if not o or o[-1]!=p:o.append(p)
    return o
# rivers: bank to bank
R={'northwest-river':([1,2,3],[4,5,6]),
   'middle-river':([7,8,10,9,11,12,14,13,15],[16,17,19,18,20,21,23,22,24]),
   'east-river':([29,30,32,31,33,34,35],[36,37,38,39,40,41,43,42,44]),
   'south-river':([47,48,50,49,51],[52,53,55,54,56])}
water=[]
for a,(l,r) in R.items():
    p=chain(l)+chain(r); water.append(Polygon(p).buffer(0))
    G[a].append(f'<path id="water.{a}" class="rm-f-water" data-layer="water" d="{d(p)}"/>')
# footpath
C="784,1628 783,1462 774,1452 762,1451 753,1443 750,1428 742,1421 730,1419 721,1412 720,1370 716,1360 707,1355 697,1355 688,1346 688,1208 692,1200 702,1196 714,1193 720,1182 720,1080 723,1072 731,1068 870,1068 878,1061 881,1050 885,1040 895,1036 935,1036 943,1029 943,916 938,908 922,906 912,898 911,826 915,818 926,812 938,808 944,799 944,724 950,717 957,716 998,716 1008,702 1010,692 1020,684 1220,684 1230,693 1233,707 1243,716 1318,716 1328,725 1328,860 1331,869 1340,876 1351,876 1360,886 1361,897 1371,907 1384,908 1391,917 1391,1052"
line=LineString([tuple(map(int,p.split(','))) for p in C.split()])
domes=[('dome-north',744,968,62),('dome-middle',818,1298,62),('dome-south',751,1622,62),('dome-small',1054,807,32)]
road=line.buffer(4,cap_style=2,join_style=1,quad_segs=2)
road=road.difference(Point(751,1622).buffer(60)); road=road.simplify(.4)
# the south bridge has collapsed: the path stops on each stub (F002)
north=road.intersection(box(0,0,2048,1541)); south=road.intersection(box(770,1554,800,1600))
whole=road; road=max(getattr(north,'geoms',[north]),key=lambda g:g.area); south=max(getattr(south,'geoms',[south]),key=lambda g:g.area)
F='bamboo-forest'
G[F].append(f'<path id="footpath" class="rm-f-road" data-layer="decorations" d="{d(road.exterior.coords[:-1])}"/>')
G[F].append(f'<path id="footpath-south" class="rm-f-road" data-layer="decorations" d="{d(south.exterior.coords[:-1])}"/>')
road=whole
for n,x,y,r in domes:
    G[F].append(f'<circle id="{n}" data-layer="landmarks" class="rm-f-paper rm-s-building" cx="{x}" cy="{y}" r="{r}"/>')
    import math
    pts=[(x+r*k*math.cos(math.radians(a+7*r)),y+r*k*math.sin(math.radians(a+7*r))) for a,k in zip(range(0,360,30),(.84,.76,.85,.8,.72,.84,.86,.78,.85,.74,.83,.8))]
    mid=[((a[0]+b[0])/2,(a[1]+b[1])/2) for a,b in zip(pts,pts[1:]+pts[:1])]
    G[F].append(f'<path id="{n}.dark" data-layer="landmarks" class="rm-f-tree" d="M{mid[-1][0]:.0f} {mid[-1][1]:.0f} '+' '.join(f'Q{p[0]:.0f} {p[1]:.0f} {q[0]:.0f} {q[1]:.0f}' for p,q in zip(pts,mid))+' Z"/>')
# shrine
S='shrine'
for y in (1053,1057,1061): G[S].append(f'<line id="stair-{y}" class="rm-s-stair" data-layer="stairs" x1="1389" y1="{y}" x2="1395" y2="{y}"/>')
for i,y in enumerate((987,992,997,1003,1009,1014,1020,1026,1033,1039)):
    G[S].append(f'<line id="torii-{i+1}" class="rm-s-decoration" data-layer="landmarks" x1="1387" y1="{y}" x2="1396" y2="{y}"/>')
for n,x in (('west',1386),('east',1396)): G[S].append(f'<rect id="stone-gate-{n}" class="rm-f-ink_deco" data-layer="landmarks" x="{x}" y="1061" width="3" height="3"/>')
for i,p in enumerate(("1399,1053 1406,1053 1408,1058 1404,1062 1399,1059","1405,1064 1410,1063 1414,1071 1411,1080 1404,1080 1402,1074","1375,1066 1379,1066 1382,1071 1381,1076 1375,1072","1378,1055 1383,1055 1384,1059 1380,1060")):
    G[S].append(f'<polygon id="boulder-{i+1}" class="rm-f-paper rm-s-decoration" data-layer="landmarks" points="{p}"/>')
# the torii of the game map, upright, at the end of the cleft
tx,ty=1392,1120
G[S].append(f'<path id="torii" class="rm-s-building" data-layer="landmarks" d="M{tx-22} {ty} Q{tx} {ty+6} {tx+22} {ty} M{tx-19} {ty+12} L{tx+19} {ty+12} M{tx-11} {ty+4} L{tx-13} {ty+36} M{tx+11} {ty+4} L{tx+13} {ty+36} M{tx} {ty+4} L{tx} {ty+12}"/>')
G['northwest-river'].append('<rect id="small-shrine" class="rm-f-paper rm-s-decoration" data-layer="landmarks" x="727" y="661" width="10" height="10"/>')
for i,p in enumerate(("946,856 954,856 954,853 967,853 967,858 976,858","973,861 973,870 962,870","983,877 992,877 992,884")):
    G['ruin'].append(f'<polyline id="ruin-{i+1}" class="rm-s-decoration" data-layer="decorations" points="{p}"/>')
# woods: outline round what the game map shows; compose fills it off the floor
wood=[(700,630),(790,612),(850,598),(1005,612),(1035,590),(1090,590),(1115,612),(1250,610),(1330,622),(1405,640),(1430,690),(1452,745),(1440,800),(1455,848),(1520,878),(1542,955),(1528,1030),(1530,1105),(1500,1132),(1455,1110),(1425,1088),(1350,1100),(1350,1175),(1310,1182),(1240,1140),(1222,1085),(1258,1050),(1240,975),(1232,930),(1150,905),(1065,890),(1018,955),(1010,1060),(1020,1118),(965,1135),(972,1200),(915,1262),(890,1300),(870,1375),(895,1420),(945,1470),(952,1515),(905,1570),(925,1620),(892,1668),(840,1645),(720,1530),(640,1535),(650,1470),(608,1440),(612,1295),(580,1235),(605,1180),(618,1120),(622,1062),(655,1020),(670,920),(655,865),(628,840),(650,805),(675,770),(658,695),(680,640)]
G[F].append(f'<path id="wood.bamboo" class="rm-s-wood" data-tree="palm" data-layer="decorations" d="{d(wood)}"/>')
def st(name,x,y,s=1.,flip=False):
    q=T[name]; w,h=(v*s for v in q['size_px']); ax,ay=(v*s for v in q['anchor_px'])
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if flip else ''
    return f'<use href="#rm-{name}" data-layer="decorations" x="{x-ax:.1f}" y="{y-ay:.1f}" width="{w:.1f}" height="{h:.1f}"{t}/>'
T=json.load(open('style/stencils.json'))
lines=[LineString(p) for p in W.values()]
floor=Polygon()
m=re.search(r'id="floor-100"[^>]*d="([^"]+)"',dr)
for sp in m[1].split('Z'):
    q=[tuple(map(float,a)) for a in re.findall(r'[ML]\s*([\d.]+) ([\d.]+)',sp)]
    if len(q)>2: floor=floor.symmetric_difference(Polygon(q).buffer(0))
hard=unary_union([road.buffer(2)]+water+[l.buffer(3) for l in lines]+[Point(x,y).buffer(r+3) for _,x,y,r in domes]+[box(1380,980,1412,1160)])
used=[]
big=[(872,698),(928,735),(848,758),(828,815),(896,815),(880,855),(852,890),(1004,875),(988,950),(872,965),(916,1026),(1080,670),(1240,670),(1312,702),(1124,758),(1308,920),(1347,958),(792,1142),(680,1418),(732,1500)]
miss=[]
def place(name,x,y,shape,reach):
    # nearest free spot to the game map's
    best=None
    for r in range(0,reach+1,3):
        for dx in range(-r,r+1,3):
            for dy in range(-r,r+1,3):
                if max(abs(dx),abs(dy))!=r: continue
                b=shape(x+dx,y+dy)
                if hard.intersects(b) or any(b.intersects(u) for u in used): continue
                c=dx*dx+dy*dy
                if best is None or c<best[0]: best=(c,x+dx,y+dy,b)
        if best: break
    return best
for i,(gx,gy) in enumerate(big):
    b=place('palm',gx-6,gy-5,lambda x,y:unary_union([box(x-4,y-34,x+4,y+1),box(x-20,y-46,x+20,y-28)]),21)
    if not b: miss.append(('palm',gx,gy)); continue
    used.append(b[3]); G[F].append(st('palm',b[1],b[2],random.choice((.92,.96,1,1.05)),i%3==1))
nt=0
for x,y,s in json.load(open('scratch/sprigs.json')):
    x-=6;y+=1
    if s<.65 and not Polygon(wood).contains(Point(x,y)): continue
    if not floor.contains(Point(x,y)): continue       # off the floor the wood has them
    b=place('tuft',x,y,lambda x,y:box(x-11,y-13,x+11,y+1),9)
    if not b: miss.append(('tuft',x,y)); continue
    used.append(b[3]); nt+=1; G[F].append(st('tuft',b[1],b[2],random.choice((.93,1,1.07)),nt%2==0))
M=[(530,612),(612,585),(640,632),(735,592),
   (900,612),(975,590),(1035,560),(1110,535),(1180,585),(1255,560),(1330,570),(1400,612),(1478,550),(1540,612),(1455,625),
   (1500,800),(1580,775),(1570,842),(1650,838),
   (1560,1082),(1665,1025),(1620,1092),(1710,1098),
   (1410,1322),(1487,1295),(1560,1255),(1545,1345),(1645,1290),
   (1185,1622),(1310,1572),(1270,1652),(1225,1588),
   (490,1528),(565,1490),(575,1552),
   (440,1238),(492,1275),(400,1305),
   (515,882),(590,925),(500,970),
   (1090,980),(1175,1002),(1075,1062),(1160,1072),
   (995,1222),(1165,1185),(1246,1256),(1105,1312),(1195,1342),(968,1396),(1062,1420),(1150,1452),(1255,1398),(1112,1212),(1015,1345),(1140,1386),(1300,1368),(1045,1252)]
for i,(x,y) in enumerate(M):
    G[F].append(st('mountain',x,y,random.choice((.92,.96,1,1.04,1.08)),i%2==1))
    if floor.intersects(box(x-55,y-65,x+55,y)): print('mountain on floor',x,y)
out=src
for k,v in G.items(): out=out.replace(re.search(rf'<g id="{k}"[^>]*>\n',out)[0],re.search(rf'<g id="{k}"[^>]*>\n',out)[0]+'\n'.join(v)+'\n')
open('out/decor.svg','w').write(out); print(nt,'tufts; no room:',miss)

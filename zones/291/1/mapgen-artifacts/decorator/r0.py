# r0 of 2026-12-30: starts from the placed decor.svg, writes out/decor.svg
import re,json,random
from shapely.geometry import LineString,Polygon,Point,box
from shapely.ops import unary_union
random.seed(2912)
s=open('decor.svg').read(); dr=open('drawing.svg').read()
T=json.load(open('style/stencils.json'))
def d(pts): return 'M'+' L'.join(f'{round(x)} {round(y)}' for x,y in pts)+' Z'
def pts(m): return [tuple(map(float,p.split(','))) for p in m.split()]
def poly(t):
    g=Polygon()
    for sp in t.split('Z'):
        q=[tuple(map(float,a)) for a in re.findall(r'[ML]\s*([\d.]+) ([\d.]+)',sp)]
        if len(q)>2: g=g.symmetric_difference(Polygon(q).buffer(0))
    return g
floor=unary_union([poly(t) for t in re.findall(r'id="floor-[^"]*"[^>]*d="([^"]+)"',dr)])
lines=unary_union([LineString(pts(m)) for m in re.findall(r'<polyline[^>]*points="([^"]+)"',dr)])
water=unary_union([poly(t) for t in re.findall(r'id="water\.[^"]*"[^>]*d="([^"]+)"',s)])
# footpath, the cartographer's new centre line
C="784,1628 783,1538 787,1509 787,1491 784,1463 781,1459 777,1456 759,1450 755,1446 748,1435 741,1428 727,1422 720,1415 718,1410 717,1400 720,1377 720,1372 714,1362 711,1358 693,1352 686,1347 685,1343 689,1332 690,1323 689,1261 691,1247 688,1229 689,1211 693,1200 697,1197 712,1191 716,1186 717,1178 717,1138 719,1122 719,1084 721,1080 730,1071 733,1068 743,1067 771,1067 813,1069 822,1068 861,1067 904,1039 927,1033 931,1032 934,1029 941,1013 946,982 947,933 943,924 937,917 932,914 914,906 909,898 908,842 908,837 914,830 928,814 942,803 944,799 944,778 949,746 953,735 961,725 966,721 970,719 995,715 1002,711 1031,684 1051,680 1091,685 1116,684 1139,688 1159,682 1205,685 1226,698 1250,715 1278,717 1301,723 1314,730 1326,743 1330,751 1332,761 1332,799 1329,814 1329,822 1329,860 1330,866 1335,871 1349,876 1355,881 1358,885 1362,897 1368,903 1383,913 1389,920 1390,924 1391,957 1391,1052"
def relax(cl):
    # keeps the centre line 5.5 px off the walls where there is room, else in the middle of the way
    br=[box(676,1208,700,1246),box(832,1058,864,1078),box(1246,706,1280,726),box(1380,1040,1400,1070),box(770,1530,796,1640)]
    L=LineString(cl).segmentize(8); P=[list(p) for p in L.coords]
    for it in range(60):
        for i in range(1,len(P)-1):
            x,y=P[i]; q=Point(x,y)
            if any(b.contains(q) for b in br): continue
            best=(9,x,y)
            for dx in (-1,-.5,0,.5,1):
                for dy in (-1,-.5,0,.5,1):
                    a=Point(x+dx,y+dy); D=a.distance(lines); m=((P[i-1][0]+P[i+1][0])/2,(P[i-1][1]+P[i+1][1])/2)
                    c=max(0,5.5-D)*1.0+.12*math.hypot(a.x-m[0],a.y-m[1])
                    if c<best[0]-1e-6 : best=(c,a.x,a.y)
            P[i]=[best[1],best[2]]
    return LineString(P).simplify(.7)
import math
cl=LineString(pts(C))  # relax() came out no better: the ways are only 7 to 8 px wide
road=cl.buffer(3,cap_style=2,join_style=1,quad_segs=2).simplify(.4)
big1=lambda g:max(getattr(g,'geoms',[g]),key=lambda a:a.area)
north=big1(road.intersection(box(0,0,2048,1541))); south=big1(road.intersection(box(770,1554,800,1564)))
def setd(i,g):
    global s
    s,n=re.subn(rf'(id="{i}"[^>]* d=")[^"]+',lambda m:m[1]+d(g.exterior.coords[:-1]),s); assert n==1
assert not north.interiors

off=lines
for b in ((680,1215,696,1240),(836,1060,860,1076),(1250,708,1276,724),(1380,1050,1400,1060),(775,1536,792,1545)): off=off.difference(box(*b))
near=off.intersection(north.buffer(3)); print('road within 3 px of walls:',[(round(g.length),[round(v) for v in g.bounds],round(g.distance(north),1)) for g in getattr(near,'geoms',[near])])
setd('footpath',north); 
oldsouth=re.search(r'id="footpath-south"[^>]*d="([^"]+)"',s)[1]
setd('footpath-south',big1(road.intersection(box(770,1554,800,1600)).difference(Point(751,1622).buffer(60))))
print('road off the walls by',round(north.distance(lines.difference(box(680,1215,696,1240)).difference(box(836,1060,860,1076)).difference(box(1250,708,1276,724)).difference(box(1380,1050,1400,1060)).difference(box(775,1536,792,1545))),1))
s=re.sub(r'<use href="#rm-(palm|tuft)"[^>]*/>\n','',s)
# wood
WOOD=[(700,630),(790,612),(850,598),(1005,612),(1035,590),(1090,590),(1115,612),(1250,610),(1330,622),(1405,640),(1430,690),(1452,745),(1440,800),(1455,848),(1520,878),(1542,955),(1528,1030),(1524,1070),(1490,1092),(1452,1100),(1425,1092),(1400,1050),(1330,1045),(1312,1100),(1308,1175),(1240,1140),(1222,1085),(1258,1050),(1240,975),(1232,930),(1150,905),(1065,890),(1018,955),(1010,1060),(1020,1118),(965,1135),(972,1200),(915,1262),(890,1300),(870,1375),(895,1420),(945,1470),(952,1515),(905,1570),(925,1620),(892,1668),(840,1645),(720,1530),(640,1535),(650,1470),(608,1440),(612,1295),(580,1235),(605,1180),(618,1120),(622,1062),(655,1020),(670,920),(655,865),(628,840),(650,805),(675,770),(658,695),(680,640)]
s=re.sub(r'(id="wood\.bamboo"[^>]*data-tree=")palm("[^>]* d=")[^"]+',lambda m:m[1]+'bamboo'+m[2]+d(WOOD),s)
def st(name,x,y,k=1.,flip=False,i=None):
    q=T[name]; w,h=(v*k for v in q['size_px']); ax,ay=(v*k for v in q['anchor_px'])
    t=f' transform="translate({2*x} 0) scale(-1 1)"' if flip else ''
    i=f' id="{i}"' if i else ''
    return f'<use{i} href="#rm-{name}" data-layer="decorations" x="{x-ax:.1f}" y="{y-ay:.1f}" width="{w:.1f}" height="{h:.1f}"{t}/>'
def bx(name,x,y,k,flip):
    q=T[name]; w,h=(v*k for v in q['size_px']); ax,ay=(v*k for v in q['anchor_px'])
    return box(x-(w-ax),y-ay,x+ax,y-ay+h) if flip else box(x-ax,y-ay,x-ax+w,y-ay+h)
domes=unary_union([Point(*c).buffer(r+3) for *c,r in ((744,968,62),(818,1298,62),(751,1622,62),(1054,807,32))])
hard=unary_union([floor.buffer(1),lines.buffer(3),water,domes,box(1325,1088,1700,1216),box(724,656,740,674)])
used=[]; out=[]; miss=[]
def place(name,x,y,k,flip,reach):
    best=None
    for dx in range(-reach,reach+1,2):
        for dy in range(-reach,reach+1,2):
            c=dx*dx+dy*dy
            if c>reach*reach or (best and c>=best[0]): continue
            b=bx(name,x+dx,y+dy,k,flip).buffer(-2)
            if hard.intersects(b) or any(b.intersects(u) for u in used): continue
            best=(c,x+dx,y+dy,b)
    return best
B=[(872,698),(926,727),(848,758),(828,815),(912,800),(880,855),(852,890),(1004,875),(988,950),(872,965),(916,1026),(1080,670),(1240,670),(1312,702),(1124,758),(1308,920),(1347,958),(792,1142),(680,1418),(732,1500)]
for i,(gx,gy) in enumerate(B):
    k=random.choice((.93,.96,1,1.05)); done=False
    for name,reach in (('bamboo-1',26),('bamboo-2',26),('bamboo-1',44),('bamboo-2',60),('bamboo-1',90)):
        for flip in ((i%2==1),(i%2==0)):
            b=place(name,gx-6,gy-5,k,flip,reach)
            if b: break
        if b:
            used.append(b[3]); out.append(st(name,b[1],b[2],k,flip,f'bamboo-{i+1}')); print(i+1,name,(gx,gy),'->',b[1:3],round(b[0]**.5)); break
    else: miss.append((gx,gy))
print('no room',miss)
# room in the wood round each large bamboo: compose does not keep its own plants off a stencil; a slit joins each hole to the outside
wp=Polygon(WOOD).buffer(0); base=wp
for b in used:
    h=b.buffer(5,join_style=2); c=h.centroid
    e=base.exterior.interpolate(base.exterior.project(c)); l=LineString([c,e]); l=LineString([c,(e.x+(e.x-c.x)*3/l.length,e.y+(e.y-c.y)*3/l.length)])
    wp=wp.difference(h).difference(l.buffer(1,cap_style=2))
wp=[g for g in getattr(wp,'geoms',[wp]) if g.area>400]
print('wood parts',len(wp),'holes left',[len(g.interiors) for g in wp])
W0=re.search(r'<path id="wood\.bamboo"[^>]*/>\n',s)[0]
s=s.replace(W0,''.join(f'<path id="wood.bamboo{"" if i==0 else f"-{i+1}"}" class="rm-s-wood" data-tree="bamboo" data-layer="decorations" d="{d(g.exterior.coords[:-1])}"/>\n' for i,g in enumerate(sorted(wp,key=lambda g:-g.area))))
# a few leaves at the edges of the clearings, where the game map has sprigs
inner=floor.difference(road.buffer(5)).difference(lines.buffer(2)).difference(box(875,868,945,892)); n=0;kept=[]
for x,y,q in json.load(open('mapgen-artifacts/sprigs.json')):
    x-=6; y+=8
    b=bx('bamboo-3',x,y,.93,n%2==1)
    if inner.contains(b.buffer(-3)) and all(Point(x,y).distance(p)>48 for p in kept):
        kept.append(Point(x,y)); out.append(st('bamboo-3',x,y,.93,n%2==1,f'bamboo-leaves-{n+1}')); n+=1; print('leaves',x,y)
for x,y,f in ((881,920,0),(1291,921,1)):
    n+=1; out.append(st('bamboo-3',x,y,.93,bool(f),f'bamboo-leaves-{n}')); assert floor.contains(bx('bamboo-3',x,y,.93,bool(f)).buffer(-1))
# one-way drop over the retaining wall
K=.5; X,Y=915,880
out.append(f'<use id="drop-retaining-wall" href="#rm-one-way" data-layer="decorations" x="{X-44*K:g}" y="{Y-21*K:g}" width="{112*K:g}" height="{40*K:g}" transform="rotate(180 {X} {Y})"/>')
a=s.index('\n<use href="#rm-mountain"')+1
s=s[:a]+'\n'.join(out)+'\n'+s[a:]
# torii beside the exit's arrow
tx,ty=1352,1118
s=re.sub(r'(id="torii"[^>]* d=")[^"]+',lambda m:m[1]+f'M{tx-22} {ty} Q{tx} {ty+6} {tx+22} {ty} M{tx-19} {ty+12} L{tx+19} {ty+12} M{tx-11} {ty+4} L{tx-13} {ty+36} M{tx+11} {ty+4} L{tx+13} {ty+36} M{tx} {ty+4} L{tx} {ty+12}',s)
open('out/decor.svg','w').write(s)

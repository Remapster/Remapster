import re, numpy as np, math
from shapely.geometry import *
from shapely.ops import polygonize, unary_union
from shapely import affinity
src=open('drawing.svg').read()
L={}
for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="([^"]+)"',src):
    if 'A' in m[2]: continue
    subs=[]
    for s in m[2].split('M')[1:]:
        p=[tuple(map(float,t.split(','))) for t in re.findall(r'-?[\d.]+,-?[\d.]+',s)]
        if 'Z' in s: p.append(p[0])
        subs.append(p)
    L[m[1]]=subs
def one(i): return L[i][0]
E={}   # area -> list
def add(a,x): E.setdefault(a,[]).append(x)
def D(p): return 'M'+' L'.join(f'{x:g},{y:g}' for x,y in p)
def poly(g): 
    return ' '.join(D([(round(x),round(y)) for x,y in list(r.coords)[:-1]])+' Z' for r in [g.exterior,*g.interiors])
# --- rivers: the faces between the banks
R=[f'wall-{n}' for n in (22,23,24,29,30,31,32,34,35,36,37,38)]
ls=[LineString(one(i)) for i in R]
for a,b in (((839,616),(852,616)),((838,622),(851,622)),((839,616),(838,622)),((852,616),(851,622)),
            ((998,1064),(1012,1064)),((997,1070),(1011,1070)),((998,1064),(997,1070)),((1012,1064),(1011,1070)),
            ((1192,1100),(1192,1114)),((1199,1100),(1199,1115)),((1192,1100),(1199,1100)),((1192,1114),(1199,1115))):
    ls.append(LineString([a,b]))
f=[p for p in polygonize(unary_union(ls))]
print('faces',[(round(p.area),p.bounds) for p in f])
f=[p for p in f if p.area<20000]
riv=[p for p in (unary_union(f),)]
riv=riv[0]; print(riv.geom_type, riv.area)
gs=list(riv.geoms) if riv.geom_type=='MultiPolygon' else [riv]
ids=['zanbibi','nompipi'] 
gs.sort(key=lambda g:-g.area)
for i,g in enumerate(gs): 
    print(g.bounds,len(g.interiors),g.area)
    # interior rings would be land between the rivers
    add('rivers',f'<path id="water.river{i+1}" data-layer="water" class="rm-f-water" d="{poly(g)}"/>')
lake=Polygon(one('wall-33'),[one('wall-51')])
add('rivers',f'<path id="water.lake" data-layer="water" class="rm-f-water" fill-rule="evenodd" d="{poly(lake)}"/>')
# --- two small ponds behind the gates
w=one
pn=[(819,1206),(833,1204),(846,1206),(840,1213),(840,1220),(846,1227),(832,1229),(818,1227),(825,1220),(825,1213)]
ps=[(907,1298),(908,1313),(907,1326),(900,1320),(892,1320),(884,1325),(885,1312),(884,1299),(892,1304),(900,1304)]
add('land-behind-ponds',f'<path id="water.pond-north" data-layer="water" class="rm-f-pond" d="{D(pn)} Z"/>')
add('land-behind-ponds',f'<path id="water.pond-south" data-layer="water" class="rm-f-pond" d="{D(ps)} Z"/>')
# --- sea
sea=[(0,1812),(60,1812)]+w('wall-52')+[(424,1296),(470,1292),(516,1298)]+w('wall-53')+list(reversed(w('wall-47')))
sea+=w('wall-t1a918')[1:]+w('wall-49')+w('wall-54')+[(1700,1876),(1860,1914),(2048,1950),(2048,2048),(0,2048)]
sea=[p for i,p in enumerate(sea) if i==0 or p!=sea[i-1]]
print('sea valid',Polygon(sea).is_valid)
add('coast',f'<path id="water.sea" data-layer="water" class="rm-f-water" d="{D(sea)} Z"/>')
# --- roads, from the texture
def rd(s): return [(660+x/2,560+y/2) for x,y in s]
roads={
'north-west':[(205,119),(300,120),(370,119),(480,120),(530,138),(562,140),(578,158),(580,185),(600,203),(735,202),(790,182),(858,181),(878,200),(878,290),(900,310),(1070,310),(1091,290),(1091,205),(1110,182),(1140,180),(1157,160),(1152,85)],
'west':[(367,855),(385,885),(410,885),(430,905),(452,1010),(470,1034),(600,1036),(635,1024),(670,1013),(810,1015),(833,1000),(837,965),(855,948),(885,945),(900,925),(898,830),(900,715),(918,693),(1110,692),(1165,711),(1200,717),(1220,740),(1209,770)],
'east':[(1209,770),(1199,800),(1197,885),(1180,906),(1095,907),(1071,925),(1071,1190),(1090,1248),(1083,1280),(1070,1300),(1070,1335),(1052,1354),(895,1355),(878,1375),(878,1460),(860,1482),(835,1483),(813,1505),(813,1590),(795,1610),(665,1611),(630,1602)],
'tower-east':[(1209,770),(1235,778),(1258,775)],
'south-west':[(635,1026),(641,1060),(641,1310),(625,1330),(597,1332),(580,1350),(577,1440),(558,1500),(555,1570),(580,1588),(630,1602)],
'windurst':[(630,1602),(622,1630),(624,1710)],
'tower-south':[(1083,1280),(1115,1290),(1200,1290),(1218,1308),(1218,1505),(1197,1525),(1172,1525),(1155,1545),(1150,1585)]}
def chaikin(p):
    q=[p[0]]
    for a,b in zip(p,p[1:]):
        q+=[(a[0]*.75+b[0]*.25,a[1]*.75+b[1]*.25),(a[0]*.25+b[0]*.75,a[1]*.25+b[1]*.75)]
    return q+[p[-1]]
W=np.load('scratch/road.npy')
c=[]
for k in range(4*60,4*110): 
    r=W[k*1+ (1200-560)*4-960, (660-660):] if 0 else None
mw=[W[y, 4*(980.5-660).__int__()-40:4*320+40].sum()/4 for y in range(4*(1110-560),4*(1190-560))]
print('road width px (south-west, straight):',np.median(mw))
HALF=2.5
BR=unary_union([box(834,600,860,632),box(992,1056,1018,1076),box(1186,1096,1205,1118)])
todo=[]
for k,s in roads.items():
    q=LineString(chaikin(rd(s))).simplify(.4)
    if k in('north-west','west','east'):
        q=q.difference(BR)
    for i,l in enumerate(q.geoms if hasattr(q,'geoms') else [q]): todo.append((k+(str(i+1) if hasattr(q,'geoms') else ''),l))
for k,l in todo:
    g=l.buffer(HALF,quad_segs=2,join_style=1).simplify(.35)
    pts=[(round(x*2)/2,round(y*2)/2) for x,y in g.exterior.coords[:-1]]
    if g.interiors: print('hole',k)
    add('field',f'<path id="road.{k}" data-layer="decorations" class="rm-f-road" d="{D(pts)} Z"/>')
# --- towers: the round wall with its four buttresses, open at the door and at the stairs
def tower(area,cx,cy,rot):
    g=Point(0,0).buffer(12.5,quad_segs=5)
    for a in (33,147,213,327):
        r=math.radians(a); u=(math.cos(r),math.sin(r))
        g=g.union(LineString([(0,0),(u[0]*15.5,u[1]*15.5)]).buffer(2.6,cap_style=1,quad_segs=2))
    cut=box(-3.5,-30,3.5,30)
    T=lambda q:affinity.translate(affinity.rotate(q,rot,origin=(0,0)),cx,cy)
    r1=lambda p:[(round(x,1),round(y,1)) for x,y in p]
    ring=T(g.difference(Point(0,0).buffer(9.5,quad_segs=8)).difference(cut))
    d=' '.join(D(r1(q.simplify(.2).exterior.coords[:-1]))+' Z' for q in ring.geoms)
    add(area,f'<path id="{area}.wall" data-layer="landmarks" class="rm-f-paper" d="{d}"/>')
    from shapely.ops import linemerge
    o=linemerge(g.exterior.difference(cut)); o=T(o)
    d=' '.join(D(r1(q.simplify(.2).coords)) for q in o.geoms)
    add(area,f'<path id="{area}.outline" data-layer="landmarks" class="rm-s-building" d="{d}"/>')
tower('tower-north',976,432,0); tower('tower-east',1328,944,90); tower('tower-south',1232,1392,0)
n=0
def step(area,a,b):
    global n; n+=1
    add(area,f'<path id="step-{n}" data-layer="stairs" class="rm-s-stair" d="{D([a,b])}"/>')
for y in (428,420): step('tower-north',(974,y),(978,y))
for y in (412,404): step('tower-north',(973,y),(979,y))
for x in (1332,1340): step('tower-east',(x,942),(x,946))
for x in (1348,1356): step('tower-east',(x,941),(x,947))
for y in (1396,1404): step('tower-south',(1230,y),(1234,y))
for y in (1412,1420): step('tower-south',(1229,y),(1235,y))
# --- hills
SZ={'hill':(36,34,18,32),'mountain':(120,80,60,78),'rock':(28,20,14,18)}
HULL={'hill':[(3,32),(17,2),(33,29)],'mountain':[(3,76),(23,35),(58,7),(92,23),(117,73),(72,60)]}
def sten(area,k,x,y,s=1,mir=False,i=''):
    w_,h,ax,ay=SZ[k]; w2,h2=round(w_*s,1),round(h*s,1)
    t=f' transform="translate({2*x:g} 0) scale(-1 1)"' if mir else ''
    lay='landmarks' if k!='rock' else 'decorations'
    add(area,f'<use id="{i}" data-layer="{lay}" href="#rm-{k}" x="{x-ax*s:g}" y="{y-ay*s:g}" width="{w2:g}" height="{h2:g}"{t}/>')
def hull(k,x,y,s,mir):
    ax,ay=SZ[k][2:]
    return Polygon([(x+(-1 if mir else 1)*(a-ax)*s,y+(b-ay)*s) for a,b in HULL[k]])
holes={'n':'wall-15','w':'wall-3','e':'wall-2','s':'wall-12'}
P={'n':[(998,682),(975,697),(1050,688),(1026,697),(1008,738),(1066,740),(1045,752),(1086,780)],
'w':[(1008,902),(985,920),(1037,918),(1015,940),(1063,938),(1056,978)],
'e':[(1147,945),(1173,937),(1208,946),(1176,965),(1152,988)],
's':[(1055,1193),(1058,1236),(1009,1253),(987,1268),(1029,1270),(1003,1292)]}
sc=[1.05,.9,1,.95,1.1,1.05,.92,1.08]
want={h:[('hill',x,y+30,sc[(i+len(h)+ord(h))%8],(i*3+ord(h))%5<2) for i,(x,y) in enumerate(v)] for h,v in P.items()}
import itertools
for h,items in want.items():
    H=Polygon(one(holes[h]))
    inner=H.buffer(-3.5); used=[]
    for j,(k,x,y,s,mir) in enumerate(items):
        best=None
        for dx in range(-26,27,1):
            for dy in range(-26,27,1):
                g=hull(k,x+dx,y+dy,s,mir)
                if (inner if (h,j)!=('w',5) else H.buffer(-1)).contains(g) and all(g.intersection(u).area<=(60 if (h,j)!=('w',5) else 130) for u in used):
                    c=dx*dx+dy*dy
                    if best is None or c<best[0]: best=(c,x+dx,y+dy,g)
        print(h,k,(x,y),'->',best and best[1:3])
        if best: used.append(best[3]); sten('rocks',k,best[1],best[2],s,mir,f'hills-{h}{j+1}')
sten('lake-island','hill',783,1143,.9,False,'lake-hill')
sten('rocks','rock',972,1018,1,False,'rocks-1'); sten('rocks','rock',1172,1074,.95,True,'rocks-2'); sten('rocks','rock',1297,1012,1.05,False,'rocks-3')
s=re.sub(r'(<g id="[^>]*>\n).*?(</g>)',r'\1\2',open('decor.svg').read(),flags=re.S)
for a,xs in E.items():
    s,k=re.subn(rf'(<g id="{a}" [^>]*>\n)',lambda m:m[1]+'\n'.join(xs)+'\n',s); assert k==1,a
open('out/decor.svg','w').write(s)

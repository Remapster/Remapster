import math,re
from shapely.geometry import *
from shapely.ops import unary_union,linemerge
R=28;W=7
circ=[]
def C(x,y,r=R):
    circ.append((x,y,r)); return Polygon([(x+r*math.cos(2*math.pi*i/180),y+r*math.sin(2*math.pi*i/180)) for i in range(180)])
def way(*p,w=W): return LineString(p).buffer(w,cap_style=2,join_style=2)
rooms=[(704,896),(768,832),(896,832),(768,960),(768,1344),(1088,1152),(1216,832),(1280,768),(1344,832),(1280,896),(1376,928),(1376,1056),(1280,1088),(1216,1152),(1280,1216),(1344,1152)]
halls=[ # great hall, north hall, south-west hall, east hall
 [(992,944),(992,1040),(944,992),(1040,992),(960,960),(1024,960),(960,1024),(1024,1024)],
 [(1088,832),(1072,864),(1088,896),(1120,912),(1152,896)],
 [(832,1152),(768,1216),(896,1216),(800,1232),(864,1232)],
 [(1216,960),(1216,1024),(1200,992),(1232,992)]]
fill=[Polygon([(960,932),(1024,932),(1024,960),(1052,960),(1052,1024),(1024,1024),(1024,1052),(960,1052),(960,1024),(932,1024),(932,960),(960,960)]),
 Polygon([(1088,832),(1106,832),(1118,844),(1142,868),(1152,896),(1120,912),(1088,896),(1072,864)]),
 Polygon([(805,1160),(859,1160),(887,1189),(896,1216),(896,1243),(768,1243),(768,1216),(777,1189)]),
 Polygon([(1216,960),(1232,992),(1216,1024),(1200,992)])]
ways=[
 [(921,736),(1111,736),(1120,745),(1120,786),(1134,800),(1193,800),(1216,824)],
 [(992,736),(992,786),(978,800),(919,800),(896,824)],
 [(1056,736),(1056,809),(1080,832)],
 [(768,824),(791,800),(873,800),(896,824)],
 [(760,832),(736,855),(736,873),(712,896)],
 [(640,864),(681,864),(704,888)],
 [(696,896),(672,919),(672,1106),(686,1120),(809,1120),(832,1144)],
 [(712,896),(736,919),(736,937),(760,960)],
 [(768,952),(791,928),(850,928),(864,914),(864,855),(888,832)],
 [(760,960),(736,983),(736,1056)],
 [(776,960),(800,983),(800,1042),(786,1056),(672,1056)],
 [(896,840),(919,864),(1060,864)],
 [(992,864),(992,944)],
 [(944,992),(878,992),(864,1006),(864,1129),(840,1152)],
 [(736,1120),(736,1193),(760,1216)],
 [(992,1040),(992,1120)],
 [(960,1120),(1065,1120),(1088,1144)],
 [(896,1208),(919,1184),(1065,1184),(1088,1160)],
 [(992,1184),(992,1234),(1006,1248),(1042,1248),(1056,1262),(1056,1312)],
 [(1007,1312),(1106,1312),(1120,1298),(1120,1262),(1134,1248),(1257,1248),(1280,1224)],
 [(1120,912),(1120,1047),(1129,1056),(1170,1056),(1184,1070),(1184,1129),(1208,1152)],
 [(1040,992),(1200,992)],
 [(1216,824),(1239,800),(1257,800),(1280,776)],
 [(1288,768),(1312,791),(1312,809),(1336,832)],
 [(1224,832),(1248,855),(1248,873),(1272,896)],
 [(1280,904),(1257,928),(1239,928),(1216,952)],
 [(1280,904),(1303,928),(1376,928)],
 [(1376,928),(1376,1056)],
 [(1216,1032),(1239,1056),(1257,1056),(1280,1080)],
 [(1280,1080),(1303,1056),(1376,1056)],
 [(1272,1088),(1248,1111),(1248,1129),(1224,1152)],
 [(1216,1160),(1239,1184),(1257,1184),(1280,1208)],
 [(1288,1216),(1312,1193),(1312,1175),(1336,1152)],
 [(864,1232),(864,1303),(855,1312),(791,1312),(768,1336)],
 [(760,1344),(736,1367),(736,1408)]]
def fil(x,y,*q):
    o=[]
    for sx,sy in q: a,b=x+W*sx,y+W*sy; o.append(Polygon([(a-sx,b-sy),(a+6*sx,b-sy),(a+6*sx,b),(a,b+6*sy),(a-sx,b+6*sy)]))
    return o
D=[(-1,1),(1,1)];U=[(-1,-1),(1,-1)];E_=[(1,-1),(1,1)]
fl=fil(992,736,*D)+fil(1056,736,*D)+fil(992,864,*D)+fil(672,1056,*E_)+fil(736,1056,*U)+fil(736,1120,*D)+fil(992,1120,*U)+fil(992,1184,*D)+fil(1056,1312,*U)
extra=[Polygon([(1007,1305),(1007,1319),(1002,1314),(1002,1310)]),
 Polygon([(1382,966),(1383,966),(1390,974),(1390,1010),(1383,1018),(1382,1018)]),
 way((1388,992),(1416,992),w=6),
 way((1350,832),(1417,832),w=6),
 way((1350,1152),(1414,1152),(1424,1162),(1424,1190),(1434,1200),(1448,1200),w=6)]
hp=[]
for h,f in zip(halls,fill): hp+= [C(*c) for c in h]+[f]
main=unary_union([C(*r) for r in rooms]+hp+[way(*w) for w in ways]+fl+extra)
arm=[(12,16),(16,12),(21,13),(29,18),(43,29),(43,35),(35,43),(29,43),(18,29),(13,21)]
arms=[(768,832,1,1),(960,960,-1,-1),(1024,960,1,-1),(960,1024,-1,1),(1024,1024,1,1),(768,1216,-1,1),(896,1216,1,1),(768,1344,-1,-1)]
AP=[Polygon([(x+sx*a,y+sy*b) for a,b in arm]) for x,y,sx,sy in arms]
main=main.difference(unary_union(AP))
print('parts',main.geom_type,len(main.interiors))
def oncirc(a,b):
    if math.dist(a,b)>2: return None
    for c in circ:
        if abs(math.dist(a,c[:2])-c[2])<.05 and abs(math.dist(b,c[:2])-c[2])<.05: return c
def ang(p,c): return math.atan2(p[1]-c[1],p[0]-c[0])
def path(co,closed):
    co=[tuple(p) for p in co]
    if closed and co[0]==co[-1]:
        k=[oncirc(co[i],co[i+1]) for i in range(len(co)-1)]
        s=next((i for i in range(len(k)) if k[i]!=k[i-1]),0)
        co=co[:-1]; co=co[s:]+co[:s]+[co[s]]
    runs=[]
    for a,b in zip(co,co[1:]):
        c=oncirc(a,b)
        if runs and c and runs[-1][0]==c: runs[-1][1].append(b)
        else: runs.append([c,[a,b]])
    r=lambda p:(round(p[0]),round(p[1]))
    P=[('M',r(co[0]))]
    for c,q in runs:
        e=r(q[-1])
        if e==P[-1][-1]: continue
        L=sum(math.dist(x,y) for x,y in zip(q,q[1:]))
        if c is None or L<5: P.append(('L',e)); continue
        card=[i for i,p in enumerate(q) if 0<i<len(q)-1 and min(abs(p[0]-c[0]),abs(p[1]-c[1]),abs(abs(p[0]-c[0])-abs(p[1]-c[1])))<.7 and i>5 and i<len(q)-6]
        card=[i for j,i in enumerate(card) if j==0 or i-card[j-1]>3]
        if len(q)>24 and card:
            cuts=[0]+card+[len(q)-1]
            sg=int(sum((ang(y,c)-ang(x,c)+math.pi)%(2*math.pi)-math.pi for x,y in zip(q,q[1:]))>0)
            for i in cuts[1:]: P.append(('A',c[2],0,sg,r(q[i])))
            continue
        d=sum((ang(y,c)-ang(x,c)+math.pi)%(2*math.pi)-math.pi for x,y in zip(q,q[1:]))
        P.append(('A',c[2],int(abs(d)>math.pi),int(d>0),e))
    # drop needless points
    ch=True
    while ch:
        ch=False
        for i in range(1,len(P)-1):
            if P[i][0]=='L' and P[i+1][0]=='L':
                a,b,c=P[i-1][-1],P[i][-1],P[i+1][-1]
                if LineString([a,c]).distance(Point(b))<.75: del P[i]; ch=True; break
    o=[]
    for s in P:
        if s[0]=='A': o.append(f"A{s[1]} {s[1]} 0 {s[2]} {s[3]} {s[4][0]} {s[4][1]}")
        else: o.append(f"{s[0]}{s[1][0]} {s[1][1]}")
    if closed:
        o.append('Z')
    return ' '.join(o)
def poly(p): return ' '.join(path(r.coords,True) for r in [p.exterior,*p.interiors])
G={'halls':[], 'stair-rooms':[], 'cells':[], 'basins':[], 'ways-out':[]}
B='rm-s-wall_built'
def el(area,layer,cls,d,id='auto'): G[area].append((layer,cls,d,id))
el('halls','floor-L0','rm-f-floor_built',poly(main))
ctx=[way((640,864),(604,864)),way((921,736),(887,736)),way((960,1120),(925,1120)),way((736,1408),(736,1467)),
 way((1416,992),(1450,992),w=6),way((1417,832),(1430,832),(1440,822),(1440,800),w=6),
 way((1448,1200),(1462,1200),(1472,1190),(1472,1168),w=6)]
for p in ctx: el('ways-out','context','rm-f-floor_built',poly(p))
# openings: exits, passages, cell doors
op=[box(639,850,640.5,880),box(920,720,921.5,750),box(959,1105,960.5,1130),box(720,1407.5,750,1409),
 box(1415.5,980,1417,1004),box(1416.5,820,1418,844),box(1447.5,1190,1449,1210)]
doors=[(752,1063,'d'),(720,1063,'d'),(752,1113,'u'),(720,1113,'u'),(1008,1127,'d'),(976,1127,'d'),(1008,1177,'u'),(976,1177,'u'),(871,1040,'r'),(871,1072,'r'),(857,1040,'l'),(857,1072,'l')]
key=[(-3,0),(-3,4),(-9,8),(-9,15),(-4,20),(4,20),(9,15),(9,8),(3,4),(3,0)]
for x,y,s in doors:
    f={'d':lambda a,b:(x+a,y+b),'u':lambda a,b:(x-a,y-b),'r':lambda a,b:(x+b,y-a),'l':lambda a,b:(x-b,y+a)}[s]
    op.append(box(x-3,y-1,x+3,y+1) if s in 'du' else box(x-1,y-3,x+1,y+3))
    el('cells','interiors','rm-s-room','M'+' L'.join('%d %d'%f(*k) for k in key))
W_=main.boundary.difference(unary_union(op))
W_=linemerge(W_) if W_.geom_type!='LineString' else W_
for l in getattr(W_,'geoms',[W_]): el('halls','walls',B,path(l.coords,l.is_ring))
# basins: outer sides, the rim towards the hall is already the hall's line
for p in AP:
    rest=p.boundary.difference(main.boundary.buffer(.01)); rest=linemerge(rest) if rest.geom_type!='LineString' else rest
    for l in getattr(rest,'geoms',[rest]):
        if l.length>3: el('basins','walls',B,path(l.coords,False))
for y in (832,1152):
    for s in (-1,1):
        el('stair-rooms','walls',B,f'M1336 {y+6*s} L1371 {y+6*s}')
        el('stair-rooms','walls',B,f'M1374 {y+6*s} L1374 {y+3*s}')
name={'halls':'Halls and corridors','stair-rooms':'Stair rooms','cells':'Cells','basins':'Sunken basins','ways-out':'Ways out'}
src=open('drawing.svg').read().split('</defs>')[0]+'</defs>\n'
n={}
for a,v in G.items():
    src+=f'<g id="{a}" data-name="{name[a]}">\n'
    for lay,cls,d,i in v:
        k='wall' if lay=='walls' else 'floor'; n[k]=n.get(k,0)+1
        src+=f'<path id="{k}-{n[k]}" data-layer="{lay}" class="{cls}" d="{d}"'+(' fill-rule="evenodd"' if lay=='floor-L0' else '')+'/>\n'
    src+='</g>\n'
open('out/drawing.svg','w').write(src+'</svg>\n'); print(n,len(src))

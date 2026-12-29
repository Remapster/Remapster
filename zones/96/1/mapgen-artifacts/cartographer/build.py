import json, re, subprocess
from shapely.geometry import shape, Polygon, LineString, Point, MultiLineString, box, GeometryCollection
from shapely.ops import unary_union, split, linemerge, snap
W=[shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features'] ]
L0=[W[0],W[1],W[2]]+[w for f,w in zip(json.load(open('walkable.geojson'))['features'],W) if f['properties']['piece'] in (4,6,13)]
# --- shores of the bays (data shore), north to south ends
shore={
 'north':[(751,623),(748,630),(747,638),(750,648),(744,657),(745,667),(747,674),(753,682),(755,689)],
 'mid':[(627,850),(623,861),(618,871),(615,884),(617,893),(620,900),(626,911)],
 'sw':[(470,1460),(462,1468),(462,1478),(457,1489),(459,1500),(464,1511),(466,1520)]}
back={'north':[(770,687),(770,628)],'mid':[(640,909),(640,853)],'sw':[(480,1510),(480,1464)]}
strips={k:Polygon(shore[k]+back[k]).buffer(0) for k in shore}
raw=unary_union(L0+[g.buffer(.4) for g in L0]).buffer(0)
# leave the gate interiors joined
raw=raw.union(box(1088,1142,1098,1162)).union(box(891,796,901,806)).union(box(643,1434,653,1446))
raw=raw.union(unary_union(list(strips.values())))
c=raw.buffer(1.5,join_style='mitre').buffer(-1.5,join_style='mitre').buffer(-.8).buffer(.8)
c=raw.buffer(1.5).buffer(-1.5)
o=c.buffer(-1.2).buffer(1.2)
c=max(o.geoms,key=lambda g:g.area) if o.geom_type!='Polygon' else o
print('pieces',[ (round(g.area),[round(v) for v in g.bounds]) for g in getattr(o,'geoms',[o])])
c=Polygon(c.exterior,[r for r in c.interiors if Polygon(r).area>5.8])
print('holes',[(round(Polygon(r).area),[round(v) for v in r.bounds]) for r in c.interiors])
json.dump(c.__geo_interface__,open('scratch/clean.json','w'))
from shapely.geometry.polygon import orient
import math
R=lambda p:(int(round(p[0])),int(round(p[1])))
def dedupe(L):
    o=[]
    for p in L:
        p=R(p)
        if not o or o[-1]!=p:o.append(p)
    return o
def simp(L,t):
    return dedupe(LineString(L).simplify(t).coords)
# mouths: name -> segment across the way
M={'n1':((1071,527),(1077,540)),'n2':((1092,692),(1108,684)),'n3':((1060,852),(1074,844)),'s0':((524,1732.5),(546,1740)),
 't1':((809,1003),(823,1003)),'t1e':((831,1034),(831,1046)),'t2':((917,994.5),(924,1002)),'t2e':((938,1055),(950,1055)),
 't3':((809,1301),(823,1301)),'t3e':((831,1257),(831,1270)),'t4':((932.5,1271.5),(938,1277)),'t4e':((938,1249),(950,1249)),
 't5':((1014.5,1124.8),(1022,1128.3)),'t5e':((993,1130),(993,1142)),'t6':((1014.5,1179.2),(1022,1175.7)),'t6e':((993,1162),(993,1174)),
 'tm':((1226,1097),(1226,1110)),'tme':((1334,1097),(1334,1110)),'sw':((676,1431.5),(681.5,1437)),'swe':((727.3,1411.3),(733,1417)),
 'led':((1496,1134),(1496,1170))}
ext=c.exterior; ME={}
for k,(a,b) in M.items():
    g=LineString([a,b]).intersection(c); gs=[x for x in getattr(g,'geoms',[g]) if x.geom_type=='LineString']
    g=max(gs,key=lambda x:x.length); ME[k]=[R(g.coords[0]),R(g.coords[-1])]; print(k,ME[k],round(g.length,1),len(gs))
# positions of mouth ends along the exterior; the ring is cut there
cuts=sorted((ext.project(Point(p)),p,k) for k,ps in ME.items() for p in ps)
from shapely.ops import substring
arcs=[]
for i,(s,p,k) in enumerate(cuts):
    s2,p2,k2=cuts[(i+1)%len(cuts)]
    if s2>s: L=list(substring(ext,s,s2).coords)
    else: L=list(substring(ext,s,ext.length).coords)[:-1]+list(substring(ext,0,s2).coords)
    arcs.append((k,k2,p,p2,L))
tun={('t1','t1e'),('t2','t2e'),('t3','t3e'),('t4','t4e'),('t5','t5e'),('t6','t6e'),('tm','tme'),('sw','swe')}
def istun(a,b): return (a,b) in tun or (b,a) in tun
W_,TR,END=[],[],[]
for k,k2,p,p2,L in arcs:
    T=istun(k,k2)
    L=[p]+L[1:-1]+[p2]
    S=simp(L,0.8 if T else 1.8)
    if k==k2: END.append((k,round(LineString(L).length)));continue
    (TR if T else W_).append((k,k2,S))
print('arcs',[(a,b,len(S)) for a,b,S in W_],'trails',[(a,b,len(S)) for a,b,S in TR],'dropped',END)
# floors: chain walls and mouth jumps
def faces(lines):
    todo=list(lines); out=[]
    while todo:
        k,k2,S=todo.pop(0); ring=list(S); names=[(k,k2)]
        while True:
            if k2==names[0][0]: break
            n=[t for t in todo if t[0]==k2]
            if not n: print('open chain',names); break
            todo.remove(n[0]); ring+=n[0][2]; k2=n[0][1]; names.append((n[0][0],k2))
        out.append((names,dedupe(ring)))
    return out
F=faces(W_); FT=faces(TR)
for n,r in F+FT: print(n,len(r),Polygon(r).is_valid,round(Polygon(r).area))
isl=[]
for r in c.interiors:
    r=list(r.coords); h=len(r)//2
    isl.append(simp(r[:h+1],1.8)[:-1]+simp(r[h:],1.8))
pillar=[(1191,1190),(1194,1188),(1197,1190),(1197,1194),(1194,1196),(1191,1194),(1191,1190)]
# ---- output
EL={}
def d(L,close=False):
    if len(L)>2 and L[0]==L[-1]: L=L[:-1];close=True
    return 'M'+' L'.join(f'{x},{y}' for x,y in L)+(' Z' if close else '')
cnt={}
def add(area,layer,cls,dd,extra='',id=None):
    p='floor' if 'floor' in layer or layer=='context' else ('ledge' if id=='ledge' else 'wall')
    cnt[p]=cnt.get(p,0)+1
    EL.setdefault(area,[]).append(f'<path id="{p}-{cnt[p]}" class="{cls}" data-layer="{layer}"{extra} d="{dd}"/>')
FF='rm-f-floor_field'
nm={}
def area(names):
    s={x for n in names for x in n}
    return 'main-canyons' if 'n1' in s else 'southwest-canyon' if 's0' in s else 'east-canyon'
def key(k): return
for n,r in F:
    a=area(n); P=Polygon(r); hs=[h for h in isl+[pillar] if P.contains(Point(Polygon(h).representative_point()))]
    P=orient(Polygon(r,hs)); 
    add(a,'floor-L0',FF,' '.join(d([R(p) for p in q.coords]) for q in [P.exterior]+list(P.interiors)))
    nm[a]=P
decks=[('main-canyons',box(891,796,901,806),[[(893,796),(893,806)],[(899,796),(899,806)]]),
       ('main-canyons',box(1088,1142,1098,1162),[[(1088,1149),(1098,1149)],[(1088,1155),(1098,1155)]]),
       ('southwest-canyon',box(643,1434,653,1446),[[(643,1437),(653,1437)],[(643,1443),(653,1443)]])]
DU=unary_union([b for _,b,_ in decks])
allW=[]
def wall(a,L,extra='',cls='rm-s-wall',id=None):
    g=LineString(L).difference(DU); g=g if g.geom_type!='MultiLineString' else linemerge(g)
    for x in getattr(g,'geoms',[g]):
        S=dedupe(x.coords)
        if len(S)>1: add(a,'walls',cls,d(S),extra,id); allW.append(S)
for n,r in F:
    for k in n:
        for kk,k2,S in W_:
            if (kk,k2)==k: wall(area(n),S)
for h in isl+[pillar]:
    a=[k for k,P in nm.items() if Polygon(P.exterior).contains(Point(h[0])) or Polygon(P.exterior).buffer(1).contains(Point(h[0]))][0]; wall(a,h)
for n,r in FT:
    add('tunnels','floor-L0','rm-f-paper',d(r,True))
for k,k2,S in TR: add('tunnels','walls','rm-s-trail',d(S))
for a,b,hid in decks:
    x0,y0,x1,y1=map(int,b.bounds)
    add('gates','floor-L1','rm-f-floor_built',d([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],True))
    P4=[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]
    for i in range(4): add('gates','walls','rm-s-wall_built',d(P4[i:i+2]))
    for h in hid: add('gates','walls-hidden','rm-s-wall',d(h))
# --- ways past exits and passages. p, q: the mouth ends in the order the ring gives
def ctx(k,s1,s2,ex=''):
    p,q=ME[k]
    if Point(p).distance(Point(s1[0]))+Point(q).distance(Point(s2[0]))>Point(q).distance(Point(s1[0]))+Point(p).distance(Point(s2[0])): p,q=q,p
    L=dedupe([p]+s1+s2[::-1]+[q]); assert Polygon(L).is_valid,k
    add('ways-out','context',FF,d(L,True),ex)
ctx('n1',[(1074,524),(1078,516),(1080,508),(1086,504),(1100,506),(1116,504)],[(1080,534),(1080,529),(1084,523),(1100,520),(1116,520)])
ctx('n2',[(1098,695),(1106,696),(1109,701),(1112,709),(1120,713),(1135,712),(1150,713)],[(1106,689),(1113,693),(1123,697),(1135,696),(1150,697)])
ctx('n3',[(1066,855),(1075,857),(1078,866),(1087,872),(1102,870),(1124,871)],[(1075,850),(1085,854),(1096,859),(1106,855),(1124,857)])
ctx('s0',[(529,1737),(523,1740),(521,1748),(511,1751),(505,1760),(499,1767),(489,1771)],[(531,1741),(526,1749),(523,1760),(516,1767),(506,1771),(498,1777)])
CV=' data-covered="yes"'
def past(k,dx,dy):
    p,q=ME[k]; add('ways-out','context',FF,d([p,(p[0]+dx,p[1]+dy),(q[0]+dx,q[1]+dy),q],True),CV)
for k,x,y in [('t1e',34,0),('t3e',34,0),('t5e',-34,0),('t6e',-34,0),('t2e',0,34),('t4e',0,-34)]: past(k,x,y)
# --- east valley, its ledge, the tunnel to the exit
A,B=sorted(ME['led'],key=lambda p:p[1])
ev1=[A,(1502,1139),(1510,1141),(1518,1138),(1523,1130),(1523,1119),(1531,1113),(1542,1112),(1550,1105),(1556,1100),(1556,1087),(1564,1082),(1568,1076),(1576,1083),(1586,1076),(1593,1081),(1600,1077),(1605,1078),(1616,1067)]
ev2=[(1616,1077),(1611,1083),(1612,1089),(1606,1096),(1612,1106),(1608,1112),(1612,1120),(1603,1130),(1597,1134),(1588,1132),(1580,1139),(1575,1146),(1575,1153),(1569,1164),(1558,1164),(1548,1172),(1548,1183),(1536,1191),(1524,1184),(1524,1173),(1513,1163),(1503,1163),B]
add('east-valley','floor-L0',FF,d(ev1+ev2,True)); wall('east-valley',ev1); wall('east-valley',ev2)
add('east-valley','walls','rm-s-wall',d([A,(1497,1146),(1498,1152),(1497,1157),B]),id='ledge')
t1=[(1616,1067),(1637,1067),(1645,1060),(1645,1055)]; t2=[(1616,1077),(1640,1074),(1649,1063),(1651,1055)]
add('tunnels','floor-L0','rm-f-paper',d(t1+t2[::-1],True)); add('tunnels','walls','rm-s-trail',d(t1)); add('tunnels','walls','rm-s-trail',d(t2))
add('ways-out','context',FF,d([(1645,1055),(1646,1048),(1653,1040),(1662,1037),(1690,1037),(1690,1042),(1664,1042),(1656,1045),(1651,1051),(1651,1055)],True),CV)
# --- west valley
wn=[(593,1083),(606,1083),(622,1082),(640,1080),(650,1083),(664,1082),(672,1080),(684,1088),(684,1099),(697,1113),(706,1113),(709,1126),(710,1138),(711,1152),(705,1159)]
ws=[(699,1154),(698,1145),(693,1140),(684,1130),(672,1131),(668,1126),(650,1125),(640,1127),(622,1126),(606,1127),(594,1128)]
sh=[(593,1083),(587,1088),(590,1094),(584,1106),(586,1118),(594,1128)]
add('west-valley','floor-L0',FF,d(wn+ws+sh[::-1][1:-1],True))
U=' data-unreached="1"'
wall('west-valley',wn,U); wall('west-valley',ws,U)
add('ways-out','context',FF,d([(705,1159),(709,1164),(718,1165),(736,1165),(768,1165),(768,1171),(736,1171),(716,1170),(704,1168),(698,1162),(699,1154)],True),CV)
# --- the coast
def near(p):
    b=min((q for S in allW for q in S),key=lambda q:math.dist(p,q)); print('coast end',p,'->',b); return b
C1=[(702,470),(701,480),(699,497),(685,522),(687,542),(675,566),(656,587),(668,603),(675,618),(677,634),(681,649),(688,661),(697,662),(713,659),(722,641),(724,622),(735,628),(743,627),near((751,623))]
C2=[near((755,689)),(752,689),(743,686),(735,687),(715,679),(695,687),(683,702),(683,714),(673,721),(661,734),(646,730),(632,720),(621,727),(617,747),(605,765),(592,764),(579,757),(561,779),(543,801),(530,812),(514,818),(498,836),(503,853),(514,870),(524,895),(535,911),(547,916),(553,914),(559,894),(566,866),(562,846),(575,850),(590,853),(608,852),(619,845),near((627,850))]
C3=[near((626,911)),(619,907),(601,908),(593,919),(588,932),(574,950),(559,961),(549,976),(538,988),(520,999),(507,1004),(496,1037),(480,1056),(469,1068),(469,1095),(478,1106),(492,1111),(505,1109),(516,1104),(525,1110),(533,1113),(548,1110),(556,1099),(564,1092),(562,1078),(566,1070),(582,1071),(592,1073)]+sh+[(593,1137),(588,1140),(582,1135),(570,1132),(566,1143),(557,1149),(559,1164),(555,1172),(547,1164),(535,1165),(531,1177),(523,1184),(521,1205),(508,1220),(497,1231),(504,1245),(509,1256),(516,1283),(530,1294),(545,1305),(535,1315),(523,1321),(508,1315),(494,1310),(480,1316),(471,1343),(445,1361),(420,1377),(400,1397),(402,1415),(412,1427),(427,1430),(427,1449),(441,1457),(454,1457),near((470,1460))]
C4=[near((466,1520)),(463,1523),(453,1518),(440,1521),(430,1520),(431,1512),(437,1502),(435,1494),(419,1484),(399,1482),(404,1463),(385,1452),(364,1450),(345,1455),(322,1467),(304,1470),(293,1493),(284,1504),(275,1510),(259,1506),(235,1522),(212,1533)]
for C in (C1,C2,C3,C4): add('coast','walls','rm-s-wall',d(dedupe(C)))
# --- the drops along the bays
c0=unary_union(L0).buffer(1.2).buffer(-1.2)
for (k,s),ar in zip(strips.items(),['main-canyons','main-canyons','southwest-canyon']):
    pass
def onring(p):
    U=unary_union([LineString(S) for S in allW]); q=U.interpolate(U.project(Point(p))); print('ledge end',p,'->',R(q.coords[0])); return R(q.coords[0])
def ledge(ar,L,id='ledge',ends=True):
    if ends: L=[onring(L[0])]+L[1:-1]+[onring(L[-1])]
    add(ar,'walls','rm-s-wall',d(L),id='ledge'); 
    if id!='ledge': EL[ar][-1]=re.sub('id="[^"]+"',f'id="{id}"',EL[ar][-1])
ledge('main-canyons',[(759,628),(757,638),(756,656),(753,660),(757,668),(759,685)])
ledge('main-canyons',[(632,853),(629,862),(628,880),(625,885),(630,898),(629,911)])
ledge('southwest-canyon',[(471,1461),(469,1472),(467,1490),(470,1505),(471,1517)])
ledge('main-canyons',[(951,981),(953,987),(953,997),(951,1003)])
ledge('main-canyons',[(918,1305),(924,1304),(933,1304),(938,1305)])
w=open('walls.svg').read()
for i in "57dc2 ebc27 4d6fa 34cad 2961a".split():
    q=[tuple(map(int,p.split(','))) for p in re.findall(r'[-\d]+,[-\d]+',re.search(f'id="wall-t{i}"[^>]* d="([^"]+)"',w)[1])]
    ledge('southwest-canyon' if i=='7fc59' else 'east-canyon' if i in('8fbbe','82dd7') else 'main-canyons',q,'ledge-t'+i,False)
NAMES={'main-canyons':'Main canyons','southwest-canyon':'Southwest canyon','east-canyon':'East canyon','east-valley':'East valley','west-valley':'West valley','tunnels':'Tunnels','gates':'Gates','ways-out':'Ways out','coast':'Coast'}
src=open('drawing.svg').read()
body=''.join(f'<g id="{k}" data-name="{NAMES[k]}">\n'+'\n'.join(EL[k])+'\n</g>\n' for k in ['ways-out','tunnels','main-canyons','southwest-canyon','east-canyon','east-valley','west-valley','coast','gates'])
open('out/drawing.svg','w').write(src.replace('</svg>',body+'</svg>'))

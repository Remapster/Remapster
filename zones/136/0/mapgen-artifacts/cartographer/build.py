import pickle,math,re,subprocess
import shapely
from shapely.geometry import LineString,Point,Polygon,box,MultiLineString
from shapely.ops import linemerge,unary_union,polygonize
S,P,arcs=pickle.load(open('scratch/arcs.pkl','rb'));W=pickle.load(open('scratch/walk.pkl','rb'))
I=lambda c:[(int(round(x)),int(round(y))) for x,y in c]
A={i:[a,b,I(l.coords)] for i,(a,b,l) in enumerate(arcs)}
def find(a,b): return next(i for i,v in A.items() if (v[0],v[1])==(a,b))
def ins(i,p):
    c=A[i][2]
    if p in c: return
    k=min(range(len(c)-1),key=lambda k:LineString(c[k:k+2]).distance(Point(p)))
    d=LineString(c[k:k+2]).distance(Point(p)); print('ins',i,p,round(d,1)); c.insert(k+1,p)
def at(i,x=None,y=None,near=None):
    l=LineString(A[i][2]);g=l.intersection(LineString([(x,0),(x,2048)]) if x else LineString([(0,y),(2048,y)]))
    q=min(getattr(g,'geoms',[g]),key=lambda q:q.distance(Point(near)));p=(int(round(q.x)),int(round(q.y)));ins(i,p);return p
F=[i for i in range(len(P)) if P[i]>=0 and W[i]>.5];print('floor faces',F)
# hand edits of the tunnel's end
i=find(9,16);c=A[i][2];A[i][2]=[(1077,1424)]+c[c.index((1076,1416)):]
i17=find(9,17);A[i17][2].append((1066,1424))
i=find(16,28);A[i][2]=[(1077,1456)]+A[i][2][1:];A[find(17,23)][2].append((1069,1454))
for k in [(9,28),(11,16),(5,9)]: del A[find(*k)]
def rep(i,a,b,new):
    c=A[i][2];p,q=c.index(a),c.index(b);assert p<q;c[p:q+1]=new
rep(find(30,34),(910,819),(925,855),[(910,819),(917,826),(917,838),(925,855)])
rep(find(30,35),(898,821),(908,849),[(898,821),(906,826),(905,838),(908,849)])
rep(find(9,17),(1093,1322),(1090,1355),[(1093,1322),(1099,1334),(1098,1348),(1090,1355)])
rep(find(9,16),(1098,1362),(1110,1338),[(1098,1362),(1110,1348),(1110,1338)])
A[find(10,18)][2].append((1386,864))
ne=(at(find(9,13),x=1267,near=(1267,844)),min(A[find(9,14)][2],key=lambda q:math.dist(q,(1265,856))))
sw=(at(find(20,26),y=1331,near=(812,1331)),at(find(20,27),y=1331,near=(820,1331))) 
nw=(at(find(30,34),y=797,near=(886,797)),at(find(30,35),y=797,near=(876,797)))
wend=((704,778),(704,790));print(ne,sw,nw)
sh=(at(find(30,35),y=904,near=(886,904)),at(find(35,39),y=904,near=(868,904)))
V=lambda i,p:min(A[i][2],key=lambda q:math.dist(q,p))
l19=(V(find(19,25),(1134,853)),V(find(15,19),(1142,868)))
l23=(at(find(23,27),y=1318,near=(888,1318)),at(find(15,23),y=1318,near=(906,1318)))
print(sh,l19,l23)
cuts=[ne,sw,nw,wend,sh,l19,l23,((1066,1424),(1077,1424))]
# faces of the final lines
al=[LineString(v[2]) for v in A.values()]+[LineString(c) for c in cuts]+[LineString([(1354,710),(1312,714)])]
fc=list(polygonize(unary_union(al)))
def owner(q):
    r=max(range(len(S)),key=lambda k:S[k].intersection(q).area);return r
for q in fc:
    p=q.representative_point()
    if 860<p.x<930 and 780<p.y<860: print('face',owner(q),round(p.x),round(p.y),round(q.area),[round(z) for z in q.bounds])
def pick(pred): 
    g=unary_union([q for q in fc if pred(owner(q),q.representative_point())]);return g
def beyond(o,p):  # parts of floor faces nobody reaches or exits
    if o==9 and (p.x>1267 and p.y<856): return True
    if o==20 and p.y>1331 and p.x<830: return True
    if o==30 and p.y<830 and p.x<890 and (p.x<872 or p.y<797): return True
    return False
floor=pick(lambda o,p:o in F and not beyond(o,p))
way=pick(lambda o,p:o==30 and beyond(o,p))
led={ '100':pick(lambda o,p:o==35 and p.y>904),'40n':pick(lambda o,p:o==19 and p.x<1134 and p.y>855),'40s':pick(lambda o,p:o==23 and p.y<1318),'40w':pick(lambda o,p:o==21),'20n':pick(lambda o,p:o==14)}
for k,g in [('floor',floor),('way',way),*led.items()]: print(k,g.geom_type,round(g.area),[round(z) for z in g.bounds])
# pits
def pit(b,lv):
    t=subprocess.run(['./mgpy','measure.py','contour',*map(str,b),'--level',str(lv),'--below','--tol','1.2'],capture_output=True,text=True).stdout
    ds=re.findall(r' d="([^"]+)"',t);pl=[Polygon([tuple(map(int,q.split(','))) for q in re.findall(r'-?\d+,-?\d+',d)]) for d in ds];return max(pl,key=lambda p:p.area)
pits=[pit((1212,828,1252,868),-5),pit((924,1308,964,1346),-5),pit((1020,1086,1060,1122),55)]
for p in pits: floor=floor.difference(p); print('pit',p.bounds,len(p.exterior.coords))
# ramps: take the crossing out, run the sides on to the top
def seg(a,b): return tuple(sorted((a,b)))
drop=set();extra=[]
def ramp(i,p,q,ep,eq):
    c=A[i][2];k=c.index(p);assert q in (c[k+1],c[k-1]),(p,c[k-1:k+2]);drop.add(seg(p,q));extra.append([p]+ep);extra.append([q]+eq)
def near(i,p): return min(A[i][2],key=lambda c:math.dist(c,p))
def R(pair,p,q,mp,mq,ep,eq):
    i=find(*pair);p=near(i,p);q=near(i,q);c=A[i][2]
    if mp: c[c.index(p)]=mp;p=mp
    if mq: c[c.index(q)]=mq;q=mq
    ramp(i,p,q,ep,eq)
R((25,30),(970,936),(968,942),None,(970,947),[(960,938),(950,938)],[(961,948),(951,949)])
R((9,15),(1096,1170),(1099,1176),(1097,1168),None,[(1088,1164),(1080,1165)],[(1090,1176),(1080,1174)])
R((15,20),(1099,1000),(1096,1006),None,(1097,1009),[(1089,1001),(1080,1002)],[(1088,1008),(1080,1010)])
R((30,36),(878,1065),(872,1070),(881,1064),None,[(882,1057),(884,1050)],[(870,1063),(872,1050)])
R((20,25),(968,1133),(974,1128),None,(979,1127),[(967,1127),(969,1116)],[(978,1120),(980,1112)])
# line groups
walk=[];far=[];coast=[]
for i,(a,b,c) in A.items():
    for p,q in zip(c,c[1:]):
        if seg(p,q) in drop: continue
        m=Point((p[0]+q[0])/2,(p[1]+q[1])/2)
        if P[a]==-1 and a==7: coast.append(LineString((p,q)));continue
        if P[a]==-1 and a in(6,8): continue
        t=walk if (floor.distance(m)<.8 or way.distance(m)<.8) else far
        t.append(LineString((p,q)))
walk+=[LineString(ne),LineString(sw)]+[LineString((p,q)) for e in extra for p,q in zip(e,e[1:])]
def merge(ls):
    g=linemerge(ls);return [I(l.coords) for l in getattr(g,'geoms',[g])]
n=[0]
def d(c,z=False): return 'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in c)+(' Z' if z else '')
def pd(g):
    o=[]
    for p in getattr(g,'geoms',[g]):
        for r in [p.exterior,*p.interiors]: o.append(d(I(r.coords)[:-1],True))
    return ' '.join(o)
def wall(c,cls='rm-s-wall',ex='',kind='wall',lay='walls'):
    n[0]+=1;z=c[0]==c[-1] and len(c)>3
    return f'<path id="{kind}-{n[0]}" class="{cls}" data-layer="{lay}"{ex} d="{d(c[:-1] if z else c,z)}"/>'
def fl(i,g,cls='rm-f-floor_field',lay='floor-L0',ex=''): return f'<path id="{i}" class="{cls}" fill-rule="evenodd" data-layer="{lay}"{ex} d="{pd(g)}"/>'
G=[]
def grp(i,name,els): G.append(f'<g id="{i}" data-name="{name}">\n'+'\n'.join(els)+'\n</g>')
U=' data-unreached="1"'
grp('snowfields','Snowfields',[fl('floor-1',floor)]+[wall(I(p.exterior.coords),ex=' data-pit="1"') for p in pits])
inner=[c for c in merge(walk)]
grp('cliffs','Cliffs beside the snowfields',[wall(c) for c in inner])
grp('high-ledges','Ledges nobody reaches',[fl(f'floor-ledge-{k}',g) for k,g in led.items()])
grp('far-cliffs','Cliffs beyond the walked floor',[wall(c,ex=U) for c in merge(far)])
cs=merge(coast)
north=[(1465,565),(1455,605),(1432,650),(1421,690),(1415,716),(1407,740),(1405,770),(1396,790),(1393,830),(1398,856),(1386,864)]
south=[(1418,1312),(1415,1344),(1424,1376),(1437,1408),(1448,1452)]
cs=merge([LineString(c) for c in cs+[north,south]])
grp('coast','Coast of the Sea of Shu\'Meyo',[wall(c) for c in cs])
grp('way-to-xarcabard','Way to Xarcabard [S]',[fl('floor-way-xarcabard',way,lay='context')])
w=[(1066,1424),(1069,1432),(1067,1446),(1071,1462),(1070,1475),(1067,1483),(1060,1486),(1047,1486),(1038,1490),(1036,1500),(1037,1518),(1039,1524),(1037,1535),(1036,1552)]
e=[(1077,1424),(1074,1434),(1076,1442),(1076,1452),(1078,1462),(1075,1468),(1076,1480),(1072,1489),(1058,1492),(1048,1493),(1044,1499),(1044,1517),(1046,1524),(1043,1532),(1043,1541),(1042,1552)]
tun=Polygon(w+e[::-1]);cx=Polygon([(1036,1552),(1036,1586),(1043,1586),(1045,1562),(1042,1552)])
grp('tunnel-to-batallia','Tunnel to Batallia Downs [S]',[fl('floor-tunnel',tun,'rm-f-paper'),fl('floor-tunnel-end',cx,'rm-f-paper','context',' data-covered="yes"'),wall(w,'rm-s-trail'),wall(e,'rm-s-trail')])
# towers: (centre, turn) flight points north before turning
T=[(752,912,0),(1104,912,0),(1008,1072,0),(1232,1040,3),(880,1200,3),(1072,1296,2)]
for k,(x,y,t) in enumerate(T,1):
    def r(pts):
        o=[]
        for a,b in pts:
            for _ in range(t): a,b=-b,a
            o.append((x+a,y+b))
        return o
    lo=[(-3,-8),(-7,-6),(-9,0),(-7,6),(-3,8)];ro=[(-a,b) for a,b in lo]
    grp(f'tower-{k}',f'Stone tower {k}',[fl(f'floor-tower-{k}',Polygon(r(lo+ro[::-1])),'rm-f-floor_built'),
      fl(f'floor-tower-{k}-flight',Polygon(r([(-3,-8),(-3,-31),(3,-31),(3,-8)])),'rm-f-paper'),
      wall(r(lo),'rm-s-wall_built'),wall(r(ro),'rm-s-wall_built'),wall(r([(-3,-8),(-3,-31)]),'rm-s-trail'),wall(r([(3,-8),(3,-31)]),'rm-s-trail')])
body='\n'.join(G)
fn=[0]
def ren(m): fn[0]+=1; return f'id="floor-{fn[0]}"'
body=re.sub(r'id="floor-[^"]+"',ren,body)
s=open('drawing.svg').read();s=s[:s.index('</defs>')+7]
open('out/drawing.svg','w').write(s+'\n'+body+'\n</svg>\n');print(n[0],'lines')

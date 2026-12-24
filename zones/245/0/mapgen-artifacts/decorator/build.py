import subprocess,math,re
U=(0.5,-0.866);V=(0.866,0.5)
def add(p,*t): return (p[0]+sum(k*d[0] for k,d in t),p[1]+sum(k*d[1] for k,d in t))
def P(p): return f"{p[0]:.0f},{p[1]:.0f}"
def P1(p): return f"{p[0]:.1f},{p[1]:.1f}"
out={}
def put(area,x): out.setdefault(area,[]).append(x)
def poly(area,id,layer,cls,pts,closed=True):
    put(area,f'<{"polygon" if closed else "polyline"} id="{id}" data-layer="{layer}" class="{cls}" points="{" ".join(P(p) for p in pts)}"/>')
def flight(area,id,p,L,w,n=None,d=-1):
    n=n or round(L/5); s=[]
    for i in range(n+1):
        a=add(p,(d*L*i/n,U)); b=add(a,(w,V)); s.append(f"M{P1(a)} L{P1(b)}")
    put(area,f'<path id="{id}" data-layer="stairs" class="rm-s-stair" d="{" ".join(s)}"/>')
def along(pts,n):
    d=[0]
    for a,b in zip(pts,pts[1:]): d.append(d[-1]+math.dist(a,b))
    r=[]
    for i in range(n+1):
        t=d[-1]*i/n
        for k in range(len(pts)-1):
            if t<=d[k+1]+1e-6:
                f=(t-d[k])/(d[k+1]-d[k]); r.append((pts[k][0]+f*(pts[k+1][0]-pts[k][0]),pts[k][1]+f*(pts[k+1][1]-pts[k][1])));break
    return r
def bend(area,id,A,B,n):
    put(area,f'<path id="{id}" data-layer="stairs" class="rm-s-stair" d="'+" ".join(f"M{P1(a)} L{P1(b)}" for a,b in list(zip(along(A,n),along(B,n)))[1:-1])+'"/>')
D="rm-s-decoration";BL="rm-f-paper rm-s-building"
# --- tower rings and arcs

def spl(id,pts):
    p=[(2*pts[0][0]-pts[1][0],2*pts[0][1]-pts[1][1])]+pts+[(2*pts[-1][0]-pts[-2][0],2*pts[-1][1]-pts[-2][1])]
    d="M"+P(pts[0])
    for i in range(1,len(p)-2):
        c1=(p[i][0]+(p[i+1][0]-p[i-1][0])/6,p[i][1]+(p[i+1][1]-p[i-1][1])/6);c2=(p[i+1][0]-(p[i+2][0]-p[i][0])/6,p[i+1][1]-(p[i+2][1]-p[i][1])/6)
        d+=f" C{P(c1)} {P(c2)} {P(p[i+1])}"
    put("approaches",f'<path id="{id}" data-layer="landmarks" class="rm-s-building" d="{d}"/>')
spl("arc.residential-west",[(1031,232),(1029,335),(1050,435),(1085,500),(1130,556),(1180,599),(1230,632)])
spl("arc.residential-east",[(1253,643),(1310,675),(1368,697),(1440,707),(1510,703),(1580,685),(1645,653),(1705,611)])
spl("ring.outer-west",[(1085,500),(1054,560),(1044,625),(1055,697),(1083,743),(1120,777)])
spl("ring.inner-west",[(1110,532),(1084,566),(1070,607),(1070,650),(1082,693),(1104,728),(1134,753)])
spl("ring.inner-east",[(1179,768),(1230,776),(1290,770),(1347,744),(1384,700)])
spl("ring.outer-east",[(1213,799),(1260,797),(1320,784),(1365,761),(1398,732),(1414,705)])
spl("arc.tower-wall",[(925,310),(945,420),(990,535),(1044,612)])
# --- crossing
poly("crossing","plinth.crossing","landmarks",BL,[add((1216,681),(a,U),(b,V)) for a,b in((8,-8),(8,8),(-8,8),(-8,-8))])
flight("crossing","stairs.residential",(1220.5,650),46,24,9,1)
bend("approaches","stairs.upper-jeuno",[(1198,661),(1174,646),(1157,634),(1142,620),(1127,607),(1112,592),(1105,584)],[(1189,677),(1164,662),(1148,650),(1133,637),(1117,623),(1102,609),(1095,601)],22)
bend("approaches","stairs.port-jeuno",[(1253,692),(1271,702),(1299,713),(1328,722),(1359,729)],[(1244,708),(1261,718),(1289,730),(1318,739),(1349,747)],22)
# --- square
F=(1100,814)
def pent(r,rot=0): return [(F[0]+r*math.cos(math.radians(a+rot)),F[1]+r*math.sin(math.radians(a+rot))) for a in(-117,-45,27,99,171)]
poly("square","fountain.basin","landmarks",BL,pent(17))
poly("square","fountain.inner","landmarks",BL,pent(9))
put("square",f'<circle id="fountain.spout" data-layer="landmarks" class="{D}" cx="1100" cy="814" r="2.5"/>')
poly("square","hedge.square","decorations","rm-f-vegetation "+D,[(1087,772),(1115,788),(1112,794),(1090,781),(1066,823),(1085,834),(1082,840),(1056,825)])
# --- chamber
g=[(1024,814),(1081,847),(1040,919),(983,886)];cx=sum(p[0] for p in g)/4;cy=sum(p[1] for p in g)/4
poly("north-street","chamber.block","landmarks","rm-f-building",[add(p,(a,U),(b,V)) for p,(a,b) in zip(g,((-1.5,1.5),(-1.5,-1.5),(1.5,-1.5),(1.5,1.5)))])
poly("north-street","chamber.outline","landmarks","rm-s-building",[(1081,847),(1024,814),(983,886),(1040,919)],False)
# --- auction house strip
poly("north-street","auction.forecourt","landmarks",D,[(1139,880),(1124,872),(1072,960)],False)
# --- overhead bars
def bar(area,id,a,b): 
    put(area,f'<path id="{id}" data-layer="landmarks" class="{D}" d="M{P(a[0])} L{P(a[1])} M{P(b[0])} L{P(b[1])}"/>')
bar("north-street","bar.north",((1047,950),(1068,962)),((1037,966),(1059,979)))
bar("south-street","bar.south",((868,1260),(889,1272)),((858,1276),(880,1289)))
bar("market-bridge","bar.walkway",((1002,1129),(1017,1138)),((991,1148),(1006,1157)))
bar("south-street","bar.gate",((781,1413),(799,1423)),((741,1483),(758,1493)))
poly("south-street","gate.inner-west","landmarks","rm-s-building",[(774,1409),(734,1479)],False)
poly("south-street","gate.inner-east","landmarks","rm-s-building",[(809,1429),(769,1499)],False)
# --- stairs of the street
flight("walkway","stairs.deck-north",(1155,852),30,12.5)
flight("market-bridge","stairs.well-north",(1021,992),35,26.5)
flight("market-bridge","stairs.well-south",(900,1202),36,25.5)
flight("walkway","stairs.deck-middle",(1041,1049),26,12)
flight("walkway","stairs.deck-south",(956,1197),26,11.5)
flight("walkway","stairs.deck-gate",(867,1349),29,12.5)
# --- market stalls (awnings) before the walkway
st=(886,1308)
a=[add(st,(-t,U),(w,V)) for t,w in((0,0),(0,-9),(40,-9),(40,0))]
poly("south-street","stalls.awnings","landmarks","rm-f-paper "+D,a)
poly("south-street","stalls.awnings-divide","landmarks",D,[add(st,(-20,U),(-9,V)),add(st,(-20,U))],False)
# --- planters
def hexa(id,c,r=5):
    poly("north-street" if c[1]<1000 else "market-bridge",id,"decorations","rm-f-paper "+D,[(c[0]+r*math.cos(math.radians(k)),c[1]+r*math.sin(math.radians(k))) for k in range(0,360,60)])
hexa("planter.north",(1023,969));hexa("planter.middle",(976,1046));hexa("planter.south",(963,1068))
# --- rooms
def slab(area,id,a,b,w):
    poly(area,id,"decorations","rm-f-paper "+D,[a,b,w(b),w(a)])
poly("room-459","counter.459","decorations","rm-f-paper "+D,[(1035,1208),(1039,1210),(1027,1231),(1023,1229)])
put("room-454",f'<path id="stalls.454" data-layer="decorations" class="{D}" d="M877,1458 L903,1476 M864,1481 L891,1497"/>')
open('scratch/areas.txt','w').write(repr(out))
s=__import__('subprocess').check_output(['git','show','d3e340e:./out/decor.svg'],text=True)
for a,x in out.items():
    s=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+"\n".join(x)+"\n",s,count=1)
open('out/decor.svg','w').write(s)

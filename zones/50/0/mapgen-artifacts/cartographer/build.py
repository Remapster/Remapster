import re,math
ROOT=__file__.rsplit('/scratch',1)[0]
tr={}
for l in open(ROOT+'/walls.svg'):
    if '<path' in l:
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',l))
        p=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',a['d'])]
        if 'Z' in a['d']: p.append(p[0])
        tr[a['id']]=p
G={}; names={}; order=[]; used=set(); n={'floor':0,'wall':0,'room':0}
def group(i,name): names[i]=name; G[i]=[]; order.append(i)
def samp(p):
    o=[]
    for a,b in zip(p,p[1:]):
        L=math.dist(a,b); k=max(1,int(L/2)); o+=[(a[0]+(b[0]-a[0])*t/k,a[1]+(b[1]-a[1])*t/k) for t in range(k)]
    return o
S={k:samp(v) for k,v in tr.items()}
def d(p,close=False): return 'M'+' L'.join('%d,%d'%tuple(q) for q in p)+(' Z' if close else '')
pend=[]
def wall(g,pts,layer='walls',ledge=False,close=False):
    G[g].append(['w',pts,layer,ledge,close]); pend.append(G[g][-1])
def hid(g,pts): wall(g,pts,'walls-hidden')
def floor(g,polys,layer='floor-L0'):
    n['floor']+=1
    G[g].insert(0,f'<path id="floor-{n["floor"]}" class="rm-f-floor_built" data-layer="{layer}" fill-rule="evenodd" d="{" ".join(d(p,1) for p in polys)}"/>')
def raw(g,sub,dd,cls='detail'):
    n['room']+=1
    s=f' data-sub-area="{sub}"' if sub else ''
    G[g].append(f'<path id="floor-{500+n["room"]}" class="rm-s-{cls}" data-layer="interiors"{s} d="{dd}"/>')
def rect(a,b,c,e): return [(a,b),(c,b),(c,e),(a,e)]
T=lambda p:[(y,x) for x,y in p]             # transpose (N hall -> W hall)
R=lambda p:[(2176-y,x+512) for x,y in p]    # NW block -> SE block
D=lambda p:[(x,y+512) for x,y in p]         # NW -> SW
M=lambda p:[(x,2176-y) for x,y in p]        # N port -> S port, west part
P=lambda p:[(2176-x,2176-y) for x,y in p]   # half turn (bays, centre)
for i,nm in [('philosophers-alley',"Philosopher's Alley"),('stoneserpent-square','Stoneserpent Square'),('port-ephramad','Port Ephramad'),('port-al-zahbi','Port Al Zahbi'),('balrahn-way','Balrahn Way'),('serpentking-square','Serpentking Square'),('way-of-the-devout','Way of the Devout'),('gladiators-alley',"Gladiator's Alley"),('pit-hall','East hall over the way to the Pit'),('passages','Covered passages and bridges'),('victory-gate','Victory Gate')]: group(i,nm)
for r in (560,561,562,563,564,565,567,568,569,570): group(f'room-{r}',f'Room {r}')
floors2=[]
def L1(g,*r): floors2.append((g,[rect(*r)]))

# ---- NW block and its quarter turn, the SE block
def block(g,F):
    W=lambda p,**k: wall(g,F(p),**k)
    H=lambda p: hid(g,F(p))
    floor(g,[F(rect(736,736,928,928)),F(rect(845,808,877,845)),F(rect(787,819,818,858))])
    # outer edge, open at the porch arms and the two bridges
    if g=='philosophers-alley':
     W([(791,736),(873,736)]); W([(892,736),(928,736),(928,873)]); W([(928,892),(928,928),(892,928)])
     W([(873,928),(736,928),(736,892)]); W([(736,873),(736,791)]); W([(736,772),(736,736),(772,736)])
    else:
     w=lambda p: wall(g,p)
     w([(1284,1248),(1248,1248),(1248,1385)]);w([(1248,1404),(1248,1440),(1284,1440)]);w([(1303,1440),(1385,1440)])
     w([(1404,1440),(1440,1440),(1440,1404)]);w([(1440,1385),(1440,1303)]);w([(1440,1284),(1440,1248),(1303,1248)])
    # inner edge, open at the stairs and the two bars
    W([(768,755),(863,755),(863,781),(832,781),(832,819),(787,819),(787,858),(818,858),(818,819)])
    W([(878,755),(909,755),(909,890),(863,890)])
    W([(878,755),(878,781),(890,781),(890,833)])
    W([(801,774),(755,774),(755,909),(787,909),(787,883),(774,883),(774,831)])
    W([(896,909),(800,909),(800,883),(832,883),(832,845),(877,845),(877,808),(845,808),(845,845)])
    H([(863,755),(878,755)]);H([(863,781),(878,781)]);H([(787,883),(800,883)]);H([(787,909),(800,909)])
    floors2.append((g,[F(rect(863,755,878,781))]));floors2.append((g,[F(rect(787,883,800,909))]))
block('philosophers-alley',lambda p:p); block('gladiators-alley',R)
g='philosophers-alley'
for F in (lambda p:p,T):
    hid(g,F([(822,755),(822,736)])); hid(g,F([(842,755),(842,736)])); floors2.append((g,[F(rect(822,736,842,755))]))

# ---- halls with their porches
def hall(g,F,sub,under):
    floor(g,[F(rect(772,700,892,736)),F(rect(791,719,873,736))])
    floor(g,[F([(781,700),(781,646),(806,646),(806,630),(858,630),(858,646),(883,646),(883,700)])])
    o=[(816,700),(781,700),(781,646),(806,646),(806,630),(858,630),(858,646),(883,646),(883,700),(848,700)]
    if not sub: wall(g,F(o))
    wall(g,F([(781,700),(772,700),(772,736)])); wall(g,F([(883,700),(892,700),(892,736)]))
    if under:
        wall(g,F([(791,736),(791,719),(822,719),(822,736)])); wall(g,F([(842,736),(842,719),(873,719),(873,736)]))
        hid(g,F([(822,719),(822,669)])); hid(g,F([(842,719),(842,669)]))
        floors2.append((g,[F(rect(822,666,842,719))])); wall(g,F([(822,719),(842,719)]))
        floor(g,[F(rect(822,719,842,736))])
    else: wall(g,F([(791,736),(791,719),(873,719),(873,736)]))
    if sub: raw(g,sub,d(F(o)),'wall_built')
hall('room-567',lambda p:p,567,0); hall('room-568',T,568,0)
hall('room-565',lambda p:T(R(p)),565,1); hall('pit-hall',R,None,1)

# ---- SW block
g='stoneserpent-square'
floor(g,[[(736,1248),(928,1248),(928,1402),(890,1402),(890,1440),(774,1440),(774,1402),(736,1402)],rect(845,1320,877,1357)])
wall(g,[(772,1248),(736,1248),(736,1402),(774,1402),(774,1440),(890,1440),(890,1402),(928,1402),(928,1303)])
wall(g,[(928,1284),(928,1248),(792,1248)])
wall(g,[(768,1267),(863,1267),(863,1293),(832,1293),(832,1357),(877,1357),(877,1320),(845,1320),(845,1357)])
wall(g,[(801,1286),(755,1286),(755,1382),(794,1382),(794,1421),(873,1421),(873,1382),(909,1382),(909,1267),(878,1267),(878,1293),(890,1293),(890,1345)])
hid(g,[(863,1267),(878,1267)]);hid(g,[(863,1293),(878,1293)]);L1(g,863,1267,878,1293)
hid(g,[(822,1421),(822,1440)]);hid(g,[(842,1421),(842,1440)]);L1(g,822,1421,842,1440)
# residential exit
floor(g,[rect(723,1334,736,1354)])
wall(g,[(736,1334),(723,1334)]);wall(g,[(736,1354),(723,1354)])
hid(g,[(736,1334),(755,1334)]);hid(g,[(736,1354),(755,1354)]);L1(g,736,1334,755,1354)

# ---- ports: west part mirrored, bay turned
def port(g,A,B):
    a=lambda p,**k: wall(g,A(p),**k); b=lambda p,**k: wall(g,B(p),**k)
    N=g=='port-ephramad'
    bay=B([(1024,691),(1024,755),(1075,755),(1075,717),(1101,691)])
    if N: out=[(992,678),(1011,678),(1011,691)]+bay+[(1165,691),(1165,678),(1184,678),(1184,890),(1146,890),(1146,928),(992,928)]
    else: out=[(992,1248),(1146,1248),(1146,1286),(1184,1286),(1184,1498),(1165,1498),(1165,1485)]+bay+[(1011,1485),(1011,1498),(992,1498)]
    floor(g,[out,B([(1101,752),(1139,752),(1139,784),(1101,784)])])
    floor(g,[B(rect(1118,627,1135,691))])
    # quay edge and pier
    b([(1165 ,691),(1135,691),(1135,627)]); b([(1118,627),(1118,691),(1101,691),(1075,717),(1075,755),(1024,755),(1024,691),(1011,691)])
    # quay steps
    b([(1011,781),(1047,781)],ledge=True); b([(1075,755),(1075,819),(1050,819),(1050,794),(1024,794)],ledge=True)
    # port office
    b([(1101,752),(1139,752),(1139,784),(1101,784),(1101,752)])
    # inner edge and stairs
    y=[(1011,678),(1011,890),(1057,890)]
    a(y); r=[(1024,909),(1129,909),(1129,870),(1165,870),(1165,678)]; a(r)
    # ends of the two raised walks, outer edges, sea walls
    a([(1165,678),(1184,678)]); a([(992,678),(1011,678)])
    # passage below the west walk
    floor(g,[A(rect(984,862,992,900)),]); floor(g,[A(rect(949,900,992,917))])
    a([(992,862),(984,862),(984,873)]); a([(984,892),(984,900),(949,900)]); a([(949,917),(992,917)])
    for q in ([(1011,862),(992,862)],[(984,873),(984,892)],[(992,917),(1002,917),(1002,879),(1011,879)]): hid(g,A(q))
    floors2.append((g,[A([(984,873),(992,873),(992,862),(1011,862),(1011,890),(1002,890),(1002,917),(992,917),(992,892),(984,892)])]))
    a(([(896,621),(928,621),(928,646)] if N else [(845,621),(877,621),(877,646)])+[(992,646),(992,873)]); a([(992,892),(992,928),(1027,928)])
g='port-ephramad'; port(g,lambda p:p,lambda p:p)
wall(g,[(1047,928),(1146,928),(1146,914)]); wall(g,[(1146,903),(1146,890),(1184,890),(1184,646),(1299,646),(1299,621),(1331,621)])
hid(g,[(1165,822),(1184,822)]);hid(g,[(1165,842),(1184,842)]);L1(g,1165,822,1184,842)
g='port-al-zahbi'; port(g,M,P)
wall(g,[(1047,1248),(1146,1248),(1146,1286),(1160,1286)]); wall(g,[(1170,1286),(1184,1286),(1184,1385)])
wall(g,[(1184,1404),(1184,1530),(1248,1530),(1248,1555),(1280,1555)])

# ---- Balrahn Way
g='balrahn-way'
floor(g,[[(608,992),(928,992),(928,1184),(608,1184),(608,1126),(627,1126),(627,1114),(608,1114),(608,1062),(627,1062),(627,1050),(608,1050)]])
wall(g,[(608,1077),(608,1062),(627,1062),(627,1050),(608,1050),(608,992),(873,992)]); wall(g,[(892,992),(928,992),(928,1184),(792,1184)])
wall(g,[(772,1184),(608,1184),(608,1126),(627,1126),(627,1114),(608,1114),(608,1099)])
wall(g,[(608,1011),(896,1011)]);wall(g,[(608,1165),(896,1165)]);wall(g,[(863,1030),(909,1030),(909,1146),(863,1146)])
for y in(1011,1165): wall(g,[(691,y),(691,1050 if y<1100 else 1126),(665,1050 if y<1100 else 1126)],ledge=True)
# ---- Serpentking Square
g='serpentking-square'
floor(g,[rect(992,992,1184,1184)])
for F in (lambda p:p,P): pass
wall(g,[(1027,992),(992,992),(992,1184),(1027,1184)]);wall(g,[(1047,992),(1184,992),(1184,1184),(1047,1184)])
wall(g,[(1030,1057),(1030,1011),(1165,1011),(1165,1152)]);wall(g,[(1011,1024),(1011,1165),(1146,1165),(1146,1119)])
# ---- Way of the Devout
g='way-of-the-devout'
def side(top):
    F=(lambda p:p) if top else M
    a=lambda p,**k: wall(g,F(p),**k)
    if top:
        a([(1267,1078),(1267,1011),(1312,1011),(1312,1024),(1325,1024),(1325,1009),(1338,1009)]) ;a([(1350,1009),(1363,1009),(1363,1024),(1376,1024),(1376,1011),(1414,1011),(1414,1024),(1427,1024),(1427,1009),(1440,1009)])
        a([(1312,1011),(1312,992)]);a([(1376,1011),(1376,992),(1414,992),(1414,1011)])
    else: a([(1280,1011),(1414,1011),(1414,1024),(1427,1024),(1427,1009),(1441,1009)]);a([(1414,1011),(1414,992)])
    a([(1452,1009),(1466,1009),(1466,1024),(1478,1024),(1478,1011),(1581,1011)]); a([(1478,1011),(1478,992),(1581,992)])
    a([(1523,1011),(1523,1050),(1498,1050)],ledge=True)
side(1);side(0)
n0=[(1248,992),(1312,992),(1312,1024),(1325,1024),(1325,1009),(1363,1009),(1363,1024),(1376,1024),(1376,992),(1414,992),(1414,1024),(1427,1024),(1427,1009),(1466,1009),(1466,1024),(1478,1024),(1478,992),(1581,992),(1581,1050),(1562,1050),(1562,1062),(1581,1062)]
s0=M([(1248,992)]+n0[9:])
floor(g,[n0+s0[::-1]])
wall(g,[(1312,992),(1248,992),(1248,1184),(1284,1184)]);wall(g,[(1303,1184),(1414,1184)])
wall(g,[(1267,1078),(1267,1146),(1313,1146)])
wall(g,[(1581,992),(1581,1050),(1562,1050),(1562,1062),(1581,1062),(1581,1114),(1562,1114),(1562,1126),(1581,1126),(1581,1184)])

# ---- covered passages (ground) and bridges (upper walk)
g='passages'
def passage(x0,x1,c,vert,skip=()):
    # x0..x1: the outer edges of the two blocks; the way runs on 19 px below each walk
    F=T if vert else (lambda p:p)
    floor(g,[F(rect(x0,c-10,x1,c+10))])
    for y in(c-10,c+10):
        wall(g,F([(x0,y),(x1,y)]))
        hid(g,F([(x0-19,y),(x0,y)]));hid(g,F([(x1,y),(x1+19,y)]))
    floors2.append((g,[F(rect(x0-19,c-10,x0,c+10))]));floors2.append((g,[F(rect(x1,c-10,x1+19,c+10))]))
passage(928,992,832,0);passage(928,992,1088,0);passage(928,992,1344,0);passage(1184,1248,1088,0);passage(1184,1248,1344,0)
passage(928,992,832,1);passage(1184,1248,832,1);passage(1184,1248,1344,1)
# the ways from Gladiator's Alley under its two halls
for F in(lambda p:p,T):
    for y in(1334,1354): hid(g,F([(1421,y),(1440,y)]))
    floors2.append((g,[F(rect(1421,1334,1440,1354))]))
def bridge(x0,x1,y0,y1,vert):
    F=T if vert else (lambda p:p)
    floor(g,[F(rect(x0,y0,x1,y1))]);
    for y in(y0,y1): wall(g,F([(x0,y),(x1,y)]))
bridge(928,984,873,892,0);bridge(928,984,1284,1303,0);bridge(1184,1248,1385,1404,0)
bridge(928,992,873,892,1);bridge(928,992,1027,1047,1);bridge(1184,1248,1027,1047,1);bridge(1184,1248,772,792,1);bridge(1184,1248,1284,1303,1)
g='victory-gate'
floor(g,[rect(582,1077,608,1099)]);floor(g,[rect(545,1077,582,1099)],'context')
for y in(1077,1099): wall(g,[(582,y),(608,y)])

# ---- rooms
raw('room-560',560,'M1452,1008 L1517,1008 L1517,978 L1514,978 L1514,949 L1526,949 L1526,927 L1533,927 L1533,837 L1443,837 L1443,927 L1450,927 L1450,949 L1462,949 L1462,978 L1433,978 L1433,1008 L1440,1008')
raw('room-561',561,'M1452,1168 L1462,1168 L1462,1176 L1534,1176 L1534,1238 L1462,1238 L1462,1244 L1430,1244 L1430,1168 L1441,1168')
raw('room-562',562,'M1350,1008 L1361,1008 L1361,988 A38,38 0 0 0 1361,920 L1361,900 L1327,900 L1327,920 A38,38 0 0 0 1327,988 L1327,1008 L1338,1008')
raw('room-563',563,'M1160,1284 L1150,1284 L1150,1214 L1214,1214 L1214,1284 L1170,1284')
raw('room-564',564,'M1148,903 L1148,894 L1215,894 L1215,958 L1148,958 L1148,914')
ship=[(1040,1578),(1037,1578),(1037,1561),(1005,1561),(1005,1558),(983,1558),(983,1607),(1005,1607),(1005,1604),(1037,1604),(1037,1588),(1040,1588)]
raw('room-569',569,d(ship));raw('room-570',570,d(P(ship)))
for g,F in(('port-al-zahbi',lambda p:p),('port-ephramad',P)):
    raw(g,None,d(F([(1041,1552),(1041,1578)]))+' '+d(F([(1041,1588),(1055,1588),(1055,1552)])))

# F007: the game map's arch tops: the outer edge bows 4 px in at each gate. (x, y, inward dx, dy, blind)
BOW=[(1088,992,0,1,1),(1088,1184,0,-1,1),(992,1088,1,0,0),(1184,1088,-1,0,0),
 (832,736,0,1,1),(736,832,1,0,1),(928,832,-1,0,0),(832,928,0,-1,0),
 (992,832,1,0,0),(1184,832,-1,0,1),(1088,928,0,-1,1),
 (832,1248,0,1,0),(736,1344,1,0,0),(928,1344,-1,0,0),(832,1440,0,-1,1),
 (1088,1248,0,1,1),(992,1344,1,0,0),(1184,1344,-1,0,0),
 (1344,1248,0,1,0),(1248,1344,1,0,0),(1440,1344,-1,0,0),(1344,1440,0,-1,0),
 (832,992,0,1,0),(928,1088,-1,0,0),(832,1184,0,-1,0),(1248,1088,1,0,0),(1344,1184,0,-1,0)]
bowed=set()
dep=lambda x,y: 3 if (x,y) in((1440,1344),(1344,1440)) else 4   # 3: clear of the doors just inside
mv={}
for x,y,dx,dy,b in BOW:
    for t in(-10,10):
        q=(x+t*abs(dy),y+t*abs(dx)); mv[q]=(q[0]+dep(x,y)*dx,q[1]+dep(x,y)*dy)
def bow(pts,only=None):
    out=[tuple(pts[0])]
    for p,q in zip(pts,pts[1:]):
        k=0 if p[1]==q[1] else 1; ins=[]
        for i,(x,y,dx,dy,b) in enumerate(BOW):
            if only and not b: continue
            if p[0]!=q[0] and p[1]!=q[1]: continue
            if k!=(0 if dy else 1): continue
            c=(x,y)
            if p[1-k]!=c[1-k] or not min(p[k],q[k])<=c[k]-14<c[k]+14<=max(p[k],q[k]): continue
            u=(1,0) if k==0 else (0,1)
            z=[(x+t*u[0]+e*dx,y+t*u[1]+e*dy) for t,e in((-14,0),(-10,dep(x,y)),(10,dep(x,y)),(14,0))]
            if q[k]<p[k]: z=z[::-1]
            ins.append((abs(c[k]-p[k]),z))
            if not only: bowed.add(i)
        for _,z in sorted(ins): out+=z
        out.append(tuple(q))
    return out
for g in G:
    for j,e in enumerate(G[g]):
        if isinstance(e,str):
            # the floor stops at a bow with no way through
            if 'data-layer="floor-L0"' in e:
                def f(m):
                    q=[tuple(map(int,v.split(','))) for v in re.findall(r'\d+,\d+',m.group(1))]
                    if q[0]==q[-1]: q=q[:-1]
                    b0=(min(x for x,y in q),min(y for x,y in q),max(x for x,y in q),max(y for x,y in q))
                    if b0[2]-b0[0]<120 or b0[3]-b0[1]<120: return m.group(0)
                    return d(bow(q+[q[0]],1)[:-1],1)
                G[g][j]=re.sub(r'(M[^Z]*Z)',f,e)
            continue
        if e[2]=='walls': e[1]=bow(e[1])
        e[1]=[mv.get(tuple(q),q) if i in(0,len(e[1])-1) else q for i,q in enumerate(e[1])]
floors2[:]=[(g,[[mv.get(tuple(q),tuple(q)) for q in p[0]]]) for g,p in floors2]
assert len(bowed)==len(BOW),set(range(len(BOW)))-bowed
for g,p in floors2:
    n['floor']+=1
    k=max([i for i,e in enumerate(G[g]) if isinstance(e,str) and 'floor-' in e]+[-1])+1
    G[g].insert(k,f'<path id="floor-{n["floor"]}" class="rm-f-floor_built" data-layer="floor-L1" d="{d(p[0],1)}"/>')
# a gate's edges are lines of their own, so that each reads as the edge of the bar over the street
def split(pts,a,b):
    for i,(p,q) in enumerate(zip(pts,pts[1:])):
        for k in (0,1):
            o=1-k
            if p[k]==q[k]==a[k]==b[k]:
                lo,hi=sorted((p[o],q[o])); u,v=sorted((a[o],b[o]))
                if lo<=u and v<=hi and hi>lo:
                    m,e=(a,b) if (a[o]<b[o])==(p[o]<q[o]) else (b,a)
                    A=pts[:i+1]+([m] if m!=p else []); B=([e] if e!=q else [])+pts[i+1:]
                    return [z for z in (A,[m,e],B) if len(z)>1]
    return None
cuts=[]
for g,p in floors2:
    c=p[0]+[p[0][0]]
    cuts+=[(tuple(a),tuple(b)) for a,b in zip(c,c[1:]) if math.dist(a,b)>=12]
for g in G:
    out=[]
    for e in G[g]:
        if isinstance(e,str) or e[2]!='walls' or len(e[1])<2: out.append(e); continue
        parts=[[tuple(q) for q in e[1]]]; done=[]
        while parts:
            z=parts.pop(0)
            for a,b in cuts:
                if {a,b}=={z[0],z[-1]} and len(z)==2: continue
                t=split(z,a,b)
                if t: parts=t+parts; break
            else: done.append(z)
        out+=[['w',z,e[2],e[3],e[4]] for z in done]
    G[g]=out
pend=[e for g in order for e in G[g] if not isinstance(e,str)]
# ids: each line takes the id of the traced line it follows furthest
# first the ids of the round before (scratch/round1.svg), so that a line keeps its name; then the traced ones
old={}
for l in open(ROOT+'/scratch/round1.svg'):
    m=re.match(r'<path id="([^"]+)".*data-layer="(walls|walls-hidden)".* d="([^"]+)"',l)
    if m: old[m.group(1)]=(m.group(2),samp([tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',m.group(3))]))
def near(s,t,r): return sum(1 for q in s if any(abs(q[0]-u[0])<r and abs(q[1]-u[1])<r for u in t))
idof={}
def give(sc):
    for c,i,k in sorted(sc,reverse=True):
        if i not in idof and k not in used: idof[i]=k; used.add(k)
P2=[samp([tuple(q) for q in e[1]]) for e in pend]
give([(c/max(len(s),len(t)),i,k) for i,s in enumerate(P2) for k,(lay,t) in old.items() if lay==pend[i][2]
      for c in [near(s,t,5)] if c>=.6*len(s) and c>=.5*len(t)])
led={k.replace('ledge-t','wall-t') for k in used}
give([(c,i,k) for i,s in enumerate(P2) if i not in idof for k,t in S.items() if k not in led for c in [near(s,t,4)] if c>=4 and c>=.5*len(s)])
num=max(int(k.split('-')[1]) for k in old if k.split('-')[1].isdigit())
for i,e in enumerate(pend):
    if i in idof: w=idof[i] if idof[i] in old else idof[i].replace('wall-','ledge-') if e[3] else idof[i]
    else: num+=1; w=('ledge-' if e[3] else 'wall-')+str(num)
    e[0]=f'<path id="{w}" class="rm-s-wall_built" data-layer="{e[2]}" d="{d(e[1])}"/>'
ids=[re.search('id="([^"]+)"',e[0]).group(1) for e in pend]; assert len(ids)==len(set(ids))
src=open(ROOT+'/drawing.svg').read(); head=src[:src.index('</defs>')+7]
out=head+'\n'
for g in order:
    out+=f'<g id="{g}" data-name="{names[g]}">\n'+'\n'.join(e if isinstance(e,str) else e[0] for e in G[g])+'\n</g>\n'
open(ROOT+'/out/drawing.svg','w').write(out+'</svg>\n')
print(len(pend),'lines',len(idof),'with traced ids')

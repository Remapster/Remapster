import re,collections
els=collections.OrderedDict(); names={}
cnt=collections.Counter()
def area(i,n): names[i]=n; els.setdefault(i,[])
def fmt(ps): return 'M'+' L'.join(f'{x} {y}' for x,y in ps)
def add(a,layer,cls,d,kind,extra=''):
    cnt[kind]+=1; els[a].append(f'<path id="{kind}-{cnt[kind]}" class="{cls}" data-layer="{layer}" {extra}d="{d}"/>')
def floor(a,ps,layer='floor-L0',cls='rm-f-floor_built',extra=''): add(a,layer,cls,fmt(ps)+' Z','floor',extra)
def rect(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def W(a,*ps,layer='walls',cls='rm-s-wall_built'):
    add(a,layer,cls,fmt(ps),'wall')
def box(a,x0,y0,x1,y1): add(a,'walls','rm-s-wall_built',fmt(rect(x0,y0,x1,y1))+' Z','wall')
def H(a,*ps): W(a,*ps,layer='walls-hidden')
def paper(a,ps,layer='floor-L0',extra=''): floor(a,ps,layer,'rm-f-paper',extra)
def T(a,*ps): W(a,*ps,cls='rm-s-trail')
def ring(sides):
    """clockwise sides (p,q,features) -> floor points and wall lines. bow c / gap lo hi / rec lo hi depth"""
    pts=[];walls=[[]]
    def P(p,w=True):
        if not pts or pts[-1]!=p: pts.append(p)
        if w and (not walls[-1] or walls[-1][-1]!=p): walls[-1].append(p)
    for p,q,fs in sides:
        dx=(q[0]>p[0])-(q[0]<p[0]); dy=(q[1]>p[1])-(q[1]<p[1]); n=(-dy,dx)
        def at(c,d=0): return (c+n[0]*d,p[1]+n[1]*d) if dx else (p[0]+n[0]*d,c+n[1]*d)
        s=dx or dy
        P(p)
        out=[]
        for f in fs:
            if f[0]=='bow': c=f[1]; out.append((c-11*s,[(c-11*s,0),(c-7*s,4),(c+7*s,4),(c+11*s,0)]))
            if f[0]=='rec':
                a,b=sorted(f[1:3],key=lambda v:v*s); out.append((a,[(a,0),(a,-f[3]),(b,-f[3]),(b,0)]))
            if f[0]=='gap':
                a,b=sorted(f[1:3],key=lambda v:v*s); out.append((a,(a,b)))
        for k,o in sorted(out,key=lambda t:t[0]*s):
            if isinstance(o,tuple): P(at(o[0])); walls.append([]); P(at(o[1]))
            else:
                for c,d in o: P(at(c,d))
        P(q)
    if pts[0]==pts[-1]: pts.pop()
    if len(walls)>1 and walls[0][0]==walls[-1][-1]: walls[0]=walls.pop()+walls[0][1:]
    return pts,[w for w in walls if len(w)>1]
def block(a,sides):
    pts,ws=ring(sides); floor(a,pts)
    for w in ws: W(a,*w)
bow=lambda c:('bow',c)
gap=lambda a,b:('gap',a,b)
rec=lambda a,b,d=10:('rec',a,b,d)
def bar(a,ps): floor(a,ps,'floor-L1')
# tunnel under an upper walk; axis v: runs north-south. o=outer line, i=inner line
def under(a,axis,c,o,i,closed=None):
    s=1 if i>o else -1; b=o+4*s; e=b if closed is None else closed
    lo,hi=c-11,c+11
    q=(lambda u,v:(u,v)) if axis=='v' else (lambda u,v:(v,u))
    j=o-0
    bar(a,[q(lo,i),q(lo,o),q(c-7,b) ,q(c+7,b),q(hi,o),q(hi,i)] if closed is None else [q(lo,i),q(lo,e),q(hi,e),q(hi,i)])
    if closed is None: H(a,q(lo,i),q(lo,o)); H(a,q(hi,i),q(hi,o))
    else: H(a,q(lo,i),q(lo,e),q(hi,e),q(hi,i))
def ew(a,x0,x1,y0,y1):   # covered way east-west, reaching to the bow
    T(a,(x0,y0),(x1,y0)); T(a,(x0,y1),(x1,y1))
def ns(a,x0,x1,y0,y1):
    T(a,(x0,y0),(x0,y1)); T(a,(x1,y0),(x1,y1))

area('philosophers-alley',"Philosopher's Alley"); area('north-port','North port'); area('balrahn-way','Balrahn Way')
area('serpentking-square','Serpentking Square'); area('way-of-the-devout','Way of the Devout'); area('stoneserpent-square','Stoneserpent Square')
area('south-port','South port'); area('gladiators-alley',"Gladiator's Alley"); area('links','Covered ways between the blocks')
area('sea-walls','Sea walls')

# ---------- covered ways between the blocks: floors first
L='links'
for x0,x1,y in [(928,992,832),(928,992,1088),(1184,1248,1088),(928,992,1344),(1184,1248,1344)]:
    a,b,c,d=x0,x1,y-11,y+11
    paper(L,[(a,c),(b,c),(b+4,y-7),(b+4,y+7),(b,d),(a,d),(a-4,y+7),(a-4,y-7)]); ew(L,a,b,c,d)
for y0,y1,x in [(928,992,832),(1184,1248,832),(1184,1248,1344)]:
    a,b,c,d=y0,y1,x-11,x+11
    paper(L,[(c,a),(x-7,a-4),(x+7,a-4),(d,a),(d,b),(x+7,b+4),(x-7,b+4),(c,b)]); ns(L,c,d,a,b)
# upper corridors
for x0,x1,y in [(928,992,884),(928,992,1292),(1184,1248,1395)]:
    paper(L,rect(x0,y-10,x1,y+10)); 
ew(L,928,992,874,894); ew(L,928,992,1282,1302); ew(L,1184,1248,1385,1405)
for y0,y1,x in [(928,992,885),(1184,1248,781),(928,992,1038),(1184,1248,1038),(1184,1248,1293)]:
    paper(L,rect(x-10,y0,x+10,y1)); ns(L,x-10,x+10,y0,y1)

# ---------- NW block
a='philosophers-alley'
def halls(a,m,p7=False):
    """the entrance hall and the open shop; m maps north-west coordinates to the block"""
    M=lambda ps:[m(*p) for p in ps]
    paper(a,M([(772,736),(772,702),(818,702),(818,698),(846,698),(846,702),(892,702),(892,736),(875,736),(875,720),(791,720),(791,736)]))
    T(a,*M([(772,736),(772,702),(818,702),(818,698)])); T(a,*M([(846,698),(846,702),(892,702),(892,736)]))
    T(a,*M([(791,736),(791,720),(875,720),(875,736)]))
def shop(g,sub,m):
    M=lambda ps:[m(*p) for p in ps]
    d=fmt(M([(818,698),(781,698),(781,646),(806,646),(806,631),(858,631),(858,646),(883,646),(883,698),(846,698)]))
    cnt['floor']+=1
    els[g].append(f'<path id="floor-{cnt["floor"]}" class="rm-s-room" data-layer="interiors" {sub}d="{d}"/>')
nw=lambda x,y:(x,y); ww=lambda x,y:(y,x); ss=lambda x,y:(2176-x,2176-y); ee=lambda x,y:(2176-y,2176-x)
halls(a,nw); halls(a,ww)
block(a,[((736,736),(928,736),[gap(772,791),bow(832),gap(875,892)]),
 ((928,736),(928,928),[bow(832),gap(874,894)]),
 ((928,928),(736,928),[gap(875,895),bow(832)]),
 ((736,928),(736,736),[gap(772,791),bow(832),gap(875,892)])])
W(a,(761,755),(909,755),(909,890),(861,890)); W(a,(903,909),(755,909),(755,774),(802,774))
W(a,(865,755),(865,782),(833,782),(833,819),(788,819),(788,869))
W(a,(879,755),(879,782),(890,782),(890,834))
W(a,(877,794),(877,844),(833,844),(833,883),(801,883),(801,909))
W(a,(787,909),(787,883),(775,883),(775,829))
bar(a,rect(865,755,879,782)); H(a,(865,755),(879,755)); H(a,(865,782),(879,782))
bar(a,rect(787,883,801,909)); H(a,(787,883),(801,883)); H(a,(787,909),(801,909))
under(a,'v',832,928,909); under(a,'h',832,928,909)
under(a,'v',832,736,755); under(a,'h',832,736,755)
# ---------- SW block
a='stoneserpent-square'
floor(a,[(736,1333),(716,1333),(716,1355),(736,1355),(740,1351),(740,1337)],'context',extra='data-covered="no" ')
W(a,(736,1333),(716,1333)); W(a,(736,1355),(716,1355))
block(a,[((736,1248),(928,1248),[gap(771,791),bow(832),rec(875,894,12)]),
 ((928,1248),(928,1402),[gap(1282,1302),bow(1344)]),((928,1402),(890,1402),[]),((890,1402),(890,1440),[]),
 ((890,1440),(774,1440),[bow(832)]),((774,1440),(774,1402),[]),((774,1402),(736,1402),[]),
 ((736,1402),(736,1248),[bow(1344),rec(1283,1302)])])
W(a,(761,1267),(909,1267),(909,1383),(871,1383),(871,1422),(794,1422),(794,1383),(755,1383),(755,1286),(802,1286))
W(a,(865,1267),(865,1293),(833,1293),(833,1356),(877,1356),(877,1306))
W(a,(879,1267),(879,1293),(890,1293),(890,1346))
bar(a,rect(865,1267,879,1293)); H(a,(865,1267),(879,1267)); H(a,(865,1293),(879,1293))
under(a,'v',832,1248,1267); under(a,'h',1344,928,909); under(a,'h',1344,736,755); under(a,'v',832,1440,1422)
# ---------- ports (north; south is its mirror)
def port(a,N):
    f=(lambda x,y:(x,y)) if N else (lambda x,y:(x,2176-y))      # the walk mirrors
    g=(lambda x,y:(x,y)) if N else (lambda x,y:(2176-x,2176-y)) # the quay turns
    F=lambda ps:[f(*p) for p in ps]; G=lambda ps:[g(*p) for p in ps]
    # low way to the gate
    paper(a,F([(992,862),(984,862),(984,899),(949,899),(949,918),(992,918)]))
    T(a,*F([(992,862),(984,862),(984,874)])); T(a,*F([(984,894),(984,899),(949,899)])); T(a,*F([(949,918),(992,918)]))
    floor(a,[]) if 0 else None
    # floor: walk and square
    w=[(992,680),(1011,680),(1011,691)]
    if N:
        q=[(1024,691),(1024,755),(1075,755),(1075,716),(1101,691),(1118,691),(1118,628),(1135,628),(1135,691),(1165,691),(1165,680),(1184,680)]
    else:
        q=[(1041,691),(1041,628),(1058,628),(1058,691),(1075,691),(1101,716),(1101,755),(1152,755),(1152,691),(1165,691),(1165,680),(1184,680)]
    if N: e=[(1184,771),(1194,771),(1194,790),(1184,790),(1184,821),(1180,825),(1180,839),(1184,843),(1184,889)]
    else: e=[(1184,771),(1184,791),(1184,821),(1180,825),(1180,839),(1184,843),(1184,889)]
    s=[(1146,889),(1146,928),(1099,928),(1095,924),(1081,924),(1077,928),(1048,928)]
    s2=[(1028,928),(992,928),(992,894)]
    s3=[(992,874),(992,843),(996,839),(996,825),(992,821),(992,790),(982,790),(982,771),(992,771)]
    floor(a,F(w+q+e+s+s2+s3))
    if N: W(a,*F([(1184,680)]+e+s))
    else: W(a,*F([(1184,680),(1184,771)])); W(a,*F(e[1:]+s))
    W(a,*F(s2)); W(a,*F(s3+[(992,680),(1011,680),(1011,890),(1059,890)]))
    W(a,*F([(1017,909),(1127,909),(1127,871),(1165,871),(1165,680),(1184,680)]))
    # quay
    W(a,*G([(1011,691),(1024,691),(1024,755),(1075,755)]))
    W(a,*G([(1118,628),(1118,691),(1101,691),(1075,716),(1075,819),(1050,819),(1050,794),(1024,794)]))
    W(a,*G([(1135,628),(1135,691),(1165,691)])); W(a,*G([(1011,781),(1049,781)]))
    # upper floor over the low way, walls below
    bar(a,F([(992,862),(1011,862),(1011,918),(992,918)])); paper(a,F(rect(984,874,992,894)),'floor-L1')
    H(a,*F([(1011,862),(992,862)])); H(a,*F([(1011,877),(1002,877),(1002,918),(992,918)])); H(a,*F([(984,874),(984,894)]))
    y=832 if N else 1344
    under(a,'h',y,992,1011); 
    if N: under(a,'h',y,1184,1165)
    else: under(a,'h',y,1184,1165)
port('north-port',True); port('south-port',False)
# ---------- Balrahn Way
a='balrahn-way'
floor(a,[(608,1077),(566,1077),(566,1099),(608,1099)],'context')
pts,ws=ring([((608,992),(928,992),[rec(771,790,12),bow(832),gap(875,895)]),
 ((928,992),(928,1184),[rec(1027,1046),bow(1088),rec(1130,1149)]),
 ((928,1184),(608,1184),[rec(877,896,12),bow(832),gap(771,791)])])
fl=pts+[(608,1126),(627,1126),(627,1113),(608,1113),(608,1062),(627,1062),(627,1050),(608,1050)]
floor(a,fl)
ws[0]=[(560,992)]+ws[0]; ws[-1]=ws[-1]+[(560,1184)]
for w in ws: W(a,*w)
W(a,(608,992),(608,1050)); W(a,(608,1062),(608,1077)); W(a,(608,1099),(608,1113)); W(a,(608,1126),(608,1184))
box(a,589,1050,627,1062); box(a,589,1113,627,1126)
W(a,(608,1011),(903,1011)); W(a,(861,1030),(909,1030),(909,1146),(861,1146)); W(a,(608,1165),(903,1165))
W(a,(691,1011),(691,1050),(667,1050)); W(a,(667,1126),(691,1126),(691,1165))
under(a,'v',832,992,1011); under(a,'v',832,1184,1165); under(a,'h',1088,928,909)
# ---------- Serpentking Square
a='serpentking-square'
block(a,[((992,992),(1184,992),[gap(1028,1048),bow(1088)]),((1184,992),(1184,1184),[rec(1027,1046),bow(1088),rec(1130,1149)]),
 ((1184,1184),(992,1184),[bow(1088),gap(1028,1048)]),((992,1184),(992,992),[rec(1027,1046),bow(1088),rec(1130,1149)])])
W(a,(1030,1059),(1030,1011),(1165,1011),(1165,1158)); W(a,(1011,1018),(1011,1165),(1146,1165),(1146,1117))
under(a,'h',1088,992,1011); under(a,'h',1088,1184,1165)
# ---------- Way of the Devout
a='way-of-the-devout'
pts,ws=ring([((1581,1184),(1478,1184),[]) ,((1415,1184),(1248,1184),[bow(1344),gap(1283,1303)]),
 ((1248,1184),(1248,992),[rec(1027,1046),bow(1088),rec(1130,1149)]),((1248,992),(1313,992),[])])
i=pts.index((1478,1184))
fl=pts[:i+1]+[(1478,1152),(1466,1152),(1466,1168),(1427,1168),(1427,1152),(1415,1152)]+pts[i+1:]+[(1313,1024),(1325,1024),(1325,1008),(1363,1008),(1363,1024),(1376,1024),(1376,992),(1415,992),(1415,1024),(1427,1024),(1427,1008),(1466,1008),(1466,1024),(1478,1024),(1478,992),(1581,992),(1581,1050),(1562,1050),(1562,1062),(1581,1062),(1581,1113),(1562,1113),(1562,1126),(1581,1126)]
floor(a,fl)
W(a,(1415,1184),(1355,1184),(1351,1180),(1337,1180),(1333,1184),(1303,1184))
for w in ws[1:]: W(a,*w)
W(a,(1313,992),(1313,1008)); W(a,(1415,1184),(1415,1168))
U=lambda *ps: add(a,'walls','rm-s-wall_built',fmt(ps),'wall','data-unreached="1" ')
U((1376,1008),(1376,992),(1415,992),(1415,1008)); U((1516,992),(1581,992)); U((1536,1184),(1581,1184))
for x in (1313,1363,1415,1466): box(a,x,1008,{1313:1325,1363:1376,1415:1427,1466:1478}[x],1024)
for x in (1415,1466): box(a,x,1152,x+12,1168)
W(a,(1325,1008),(1338,1008)); W(a,(1350,1008),(1363,1008)); W(a,(1427,1008),(1440,1008)); W(a,(1452,1008),(1466,1008))
W(a,(1427,1168),(1441,1168)); W(a,(1453,1168),(1466,1168))
W(a,(1313,1011),(1267,1011),(1267,1146),(1315,1146)); W(a,(1376,1011),(1415,1011)); W(a,(1478,1011),(1581,1011))
W(a,(1273,1165),(1415,1165)); W(a,(1478,1165),(1581,1165))
W(a,(1523,1011),(1523,1050),(1498,1050)); W(a,(1498,1126),(1523,1126),(1523,1165))
W(a,(1581,944),(1581,1050)); W(a,(1581,1062),(1581,1113)); W(a,(1581,1126),(1581,1232))
box(a,1562,1050,1600,1062); box(a,1562,1113,1600,1126)
under(a,'h',1088,1248,1267); under(a,'v',1344,1184,1165)
# ---------- SE block
a='gladiators-alley'
halls(a,ss); halls(a,ee)
block(a,[((1248,1248),(1440,1248),[gap(1283,1303),bow(1344)]),((1440,1248),(1440,1440),[gap(1284,1301),bow(1344),gap(1385,1404)]),
 ((1440,1440),(1248,1440),[gap(1385,1404),bow(1344),gap(1284,1301)]),((1248,1440),(1248,1248),[gap(1385,1405),bow(1344)])])
W(a,(1267,1415),(1267,1267),(1402,1267),(1402,1314)); W(a,(1421,1273),(1421,1421),(1286,1421),(1286,1373))
W(a,(1267,1298),(1294,1298),(1294,1287),(1346,1287)); W(a,(1267,1313),(1294,1313),(1294,1344),(1332,1344),(1332,1389),(1382,1389))
W(a,(1306,1299),(1357,1299),(1357,1344),(1395,1344),(1395,1375),(1421,1375)); W(a,(1421,1390),(1395,1390),(1395,1401),(1342,1401))
bar(a,rect(1267,1298,1294,1313)); H(a,(1267,1298),(1267,1313)); H(a,(1294,1298),(1294,1313))
bar(a,rect(1395,1375,1421,1390)); H(a,(1395,1375),(1395,1390)); H(a,(1421,1375),(1421,1390))
under(a,'v',1344,1248,1267); under(a,'h',1344,1248,1267); under(a,'h',1344,1440,1421); under(a,'v',1344,1440,1421)
# low ways to the two gates under the halls
for m in (lambda u,v:(u,v), lambda u,v:(v,u)):
    M=lambda ps:[m(*p) for p in ps]
    paper(a,M([(1440,1333),(1512,1333),(1512,1355),(1440,1355),(1436,1351),(1436,1337)]))
    T(a,*M([(1440,1333),(1456,1333)])); T(a,*M([(1440,1355),(1456,1355)]))
    paper(a,M(rect(1456,1333,1478,1355)),'floor-L1'); bar(a,M(rect(1478,1333,1512,1355)))
    H(a,*M([(1456,1333),(1512,1333)])); H(a,*M([(1456,1355),(1512,1355)]))
# ---------- shops and rooms
for g,n in [('room-567','Room 567'),('room-568','Room 568'),('room-565','Room 565'),('east-hall','East hall'),('room-562','Room 562'),('room-560','Room 560'),('room-561','Room 561')]: area(g,n)
shop('room-567','data-sub-area="567" ',nw); shop('room-568','data-sub-area="568" ',ww); shop('room-565','data-sub-area="565" ',ss); shop('east-hall','',ee)
def room(g,sub,d,cls='rm-s-room'):
    cnt['floor']+=1; els[g].append(f'<path id="floor-{cnt["floor"]}" class="{cls}" data-layer="interiors" data-sub-area="{sub}" d="{d}"/>')
room('room-562',562,'M1338 1008 L1328 1008 L1328 987 A38 38 0 0 1 1328 919 L1328 900 L1360 900 L1360 919 A38 38 0 0 1 1360 987 L1360 1008 L1350 1008')
room('room-560',560,fmt([(1440,1008),(1433,1008),(1433,978),(1462,978),(1462,949),(1450,949),(1450,927),(1443,927),(1443,837),(1533,837),(1533,927),(1526,927),(1526,949),(1516,949),(1516,1011),(1478,1011),(1478,1008),(1452,1008)]))
room('room-561',561,fmt([(1441,1168),(1430,1168),(1430,1243),(1463,1243),(1463,1238),(1536,1238),(1536,1177),(1478,1177),(1478,1168),(1453,1168)]))
# ---------- sea walls
a='sea-walls'
W(a,(896,621),(928,621),(928,647),(992,647),(992,680)); W(a,(1184,680),(1184,647),(1299,647),(1299,621),(1331,621))
W(a,(845,1555),(877,1555),(877,1529),(992,1529),(992,1496)); W(a,(1184,1496),(1184,1529),(1248,1529),(1248,1555),(1280,1555))

from shapely.geometry import Polygon,LineString,Point
from shapely import union_all
P=lambda d:[tuple(map(int,p.split())) for p in re.sub('[MLZ]',' ,',d).replace(' ,','|').split('|') if p.strip()]
for g in els:
    up=[Polygon(P(re.search(r' d="(.*?)"',e)[1])) for h in els for e in els[h] if 'floor-L1' in e]
    new=[]
    for e in els[g]:
        d=re.search(r' d="(.*?)"',e)[1]
        if 'data-layer="walls"' not in e or 'rm-s-trail' in e or 'Z' in d: new.append(e); continue
        ps=P(d); full=[ps[0]]
        for p,q in zip(ps,ps[1:]):
            on=[v for u in up for v in u.exterior.coords if LineString([p,q]).distance(Point(v))<.01]
            on=sorted({(int(x),int(y)) for x,y in on}-{p,q},key=lambda v:abs(v[0]-p[0])+abs(v[1]-p[1]))
            full+=on+[q]
        def own(p,q):
            l=LineString([p,q])
            for n,u in enumerate(up):
                if l.difference(u.boundary.buffer(.05)).length<.2: return n
        runs=[]
        for p,q in zip(full,full[1:]):
            k=own(p,q)
            if runs and runs[-1][0]==k: runs[-1][1].append(q)
            else: runs.append([k,[p,q]])
        for k,(n,r_) in enumerate(runs):
            r_=[v for i,v in enumerate(r_) if i in(0,len(r_)-1) or (r_[i][0]-r_[i-1][0])*(r_[i+1][1]-r_[i][1])!=(r_[i][1]-r_[i-1][1])*(r_[i+1][0]-r_[i][0])]
            x=e.replace(d,fmt(r_))
            if k: cnt['wall']+=1; x=re.sub('id="wall-\\d+"',f'id="wall-{cnt["wall"]}"',x)
            new.append(x)
    els[g]=new
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
out=[head]
for g in els: out+= [f'<g id="{g}" data-name="{names[g]}">']+els[g]+['</g>']
open('out/drawing.svg','w').write('\n'.join(out+['</svg>',''])); print(cnt)

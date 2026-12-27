import numpy as np, re, contourpy
from scipy import ndimage as nd
from shapely.geometry import Polygon, LineString, MultiPolygon, Point, box
from shapely.ops import unary_union
R=np.load('scratch/R.npy').copy(); big=np.load('scratch/big.npy')
M=np.load('scratch/M.npy');V=np.load('scratch/V.npy'); H=np.where(V,M,14.85)
def cut(x0,y0,x1,y1): R[int(y0*2):int(y1*2),int(x0*2):int(x1*2)]=False
base=R.copy()
cut(870,440,1000,624); cut(1136,440,1240,681); cut(1284,440,1410,712); cut(1405,440,1562,632)
cut(1651,690,1720,790); cut(480,930,622,1095); cut(1668,994,1800,1090)
lab,n=nd.label(nd.binary_opening(R,iterations=5)); R=lab==lab[1480,2000]
R|=False
# fill rock hole and ragged massif; both are redrawn
R[1600:1980,1740:2110]=True
R[2*1364:2*1392,2*558:2*650]=True; R[2*1345:2*1362,2*585:2*646]=False
op=nd.binary_opening(R,nd.iterate_structure(nd.generate_binary_structure(2,1),14))
for x0,y0,x1,y1 in [(698,668,732,700),(1535,636,1570,672),(1603,700,1635,740),(1525,996,1565,1030),(640,860,672,892),(1636,1022,1664,1048),(608,930,636,952),(868,612,894,640),(1270,706,1300,732),(1195,650,1215,695)]: R[y0*2:y1*2,x0*2:x1*2]=op[y0*2:y1*2,x0*2:x1*2]
lab,n=nd.label(R); R=lab==lab[1480,2000]
Rf=R.astype('f4'); G=nd.gaussian_filter(Rf,4)
np.save('scratch/Rmain.npy',R)
xs=np.arange(4096)/2+.25
def polys(F,lev=.5,tol=1.3,mina=60):
    g=contourpy.contour_generator(xs,xs,F,fill_type='OuterOffset'); out=[]
    for pts,off in zip(*g.filled(lev,1e9)):
        rings=[pts[a:b] for a,b in zip(off[:-1],off[1:])]
        p=Polygon(rings[0],[r for r in rings[1:] if Polygon(r).area>mina])
        if p.area>mina: out.append(p.simplify(tol))
    return sorted(out,key=lambda p:-p.area)
big0=lambda g:max(g.geoms,key=lambda q:q.area) if g.geom_type!='Polygon' else g
rnd=lambda c:[(int(round(x)),int(round(y))) for x,y in c]
def dd(c):
    o=[]
    for p in c:
        if not o or p!=o[-1]: o.append(p)
    return o
def d(c,close=False):
    c=dd(rnd(c))
    if close and c[0]==c[-1]: c=c[:-1]
    return 'M'+' L'.join(f'{x} {y}' for x,y in c)+(' Z' if close else '')
main=polys(G,tol=1.8)[0]; print('main pts',len(main.exterior.coords),[len(i.coords) for i in main.interiors])
main=Polygon(rnd(main.exterior.coords),[rnd(i.coords) for i in main.interiors])
out={}
cnt=[0]
def add(area,layer,cls,dstr,**kw):
    cnt[0]+=1; kind='floor' if 'floor' in layer or layer=='context' else 'wall'
    ident=kw.pop('id',None) or f'{kind}-{cnt[0]}'
    ex=''.join(f' data-{k.replace("_","-")}="{v}"' for k,v in kw.items())
    out.setdefault(area,[]).append(f'<path id="{ident}" data-layer="{layer}" class="{cls}" d="{dstr}"{ex}/>')
# plateau of Revelation Rock
hh=H.copy(); rk=nd.gaussian_filter(np.where((H>12.8)|~V,1.,0.),4); mk=np.zeros_like(rk); mk[1660:1930,1790:2080]=1
rock=polys(rk*mk,tol=2)[0]; rock=Polygon(rnd(rock.exterior.coords)); print('rock',rock.bounds,len(rock.exterior.coords))
Q=(1262,717)
main=big0(main.difference(Polygon([Q,(1258,705),(1285,705),(1285,735),(1263,735),(1261,728)])))
main=main.difference(rock)
SIDE=[Q,(1270,711),(1284,712),(1290,706),(1292,697),(1298,688)]
print('J-6',[p for p in main.exterior.coords if 1235<p[0]<1290 and 700<p[1]<745])
# ---- trenches: (area, points, open)
T={
'ruin-west':[[(692,790),(746,790),(746,810),(714,810),(714,821),(782,821),(790,813),(790,778),(778,778),(778,810),(758,810),(758,787),(750,779),(726,779),(726,745),(714,745),(714,779),(692,779)]],
'ruin-northwest':[[(875,714),(854,714),(854,681),(842,681),(842,717),(850,725),(875,725)]],
'ruin-central':[
 [(1106,818),(1110,818),(1114,822),(1112,838),(1113,857),(1109,862),(1109,908),(1101,917),(1065,917),(1065,907),(1096,907),(1099,903),(1099,862),(1095,857),(1097,838),(1094,822),(1098,818),(1102,818)],
 [(1067,971),(1109,971),(1109,1013),(1067,1013),'Z'],
 [(1003,1002),(1013,1002),(1013,1031),(1017,1035),(1047,1035),(1047,1045),(1011,1045),(1003,1037),'Z'],
 [(1043,1067),(1110,1067),(1110,1077),(1050,1077),(1046,1081),(1046,1111),(1035,1111),(1035,1076),'Z'],
 [(1200,950),(1222,950),(1226,954),(1226,965),(1221,970),(1170,970),(1162,978),(1162,1013),(1173,1013),(1173,986),(1178,981),(1228,981),(1237,973),(1237,954),(1241,950),(1261,950),(1269,942),(1269,907),(1259,907),(1259,934),(1255,938),(1200,938)]],
'ruin-southeast':[[(1237,1109),(1271,1109),(1271,1098),(1237,1098)]],
'ruin-south':[[(883,1173),(906,1173),(906,1207),(918,1207),(918,1139),(910,1130),(874,1130),(874,1141),(902,1141),(906,1145),(906,1162),(883,1162)],
 [(937,1227),(967,1227),(971,1223),(971,1195),(981,1195),(981,1230),(973,1238),(937,1238),'Z']],
'ruin-scorchvale':[[(436,1333),(487,1333),(491,1337),(491,1366),(502,1366),(502,1331),(493,1322),(474,1322),(470,1318),(470,1306),(474,1302),(503,1302),(503,1291),(474,1291),(470,1287),(470,1259),(459,1259),(459,1318),(455,1322),(436,1322)]],
'high-plateau':[[(491,1430),(491,1484),(500,1493),(533,1493),(533,1483),(505,1483),(501,1479),(501,1430)]],
}
# ---- covered ways: area, centre line, width, dead end?, context centre line
C=[('ruin-west',[(790,784),(806,784),(818,777)],8,0,[(818,777),(831,784),(843,785),(850,778),(849,768)]),
('ruin-west',[(720,821),(719,835),(726,850)],8,0,[(726,850),(719,864),(719,874),(725,881),(737,881)]),
('ruin-west',[(760,821),(760,841)],11,1,None),
('ruin-northwest',[(854,688),(896,688)],8,0,[(896,688),(912,688),(912,704)]),
('ruin-northwest',[(842,696),(823,696)],11,1,None),
('ruin-central',[(1104,818),(1104,764)],8,0,[(1104,764),(1104,752),(1072,752),(1072,736)]),
('ruin-central',[(1109,872),(1129,872)],11,1,None),
('ruin-central',[(1072,917),(1072,971)],8,0,None),
('ruin-central',[(1097,971),(1097,951)],11,1,None),
('ruin-central',[(1109,976),(1136,976),(1136,1008),(1162,1008)],8,0,None),
('ruin-central',[(1067,1008),(1040,1008),(1040,1035)],8,0,None),
('ruin-central',[(1104,1013),(1104,1067)],8,0,None),
('ruin-central',[(1224,938),(1224,919)],11,1,None),
('ruin-central',[(1269,913),(1281,912),(1291,917),(1299,918)],8,0,[(1299,918),(1307,913),(1319,911),(1327,916),(1329,928)]),
('ruin-southeast',[(1264,1109),(1264,1156)],8,0,[(1264,1156),(1264,1168),(1284,1168)]),
('ruin-south',[(880,1130),(880,1117),(880,1108),(873,1103),(857,1105)],8,0,[(857,1105),(849,1100),(848,1088),(853,1072),(849,1060)]),
('ruin-south',[(918,1200),(944,1200),(944,1227)],8,0,None),
('ruin-south',[(981,1200),(992,1199),(1003,1200),(1009,1190)],8,0,[(1009,1190),(1007,1176),(1012,1168),(1026,1168)]),
('ruin-scorchvale',[(459,1265),(444,1264),(432,1259),(420,1264),(410,1265)],8,0,[(410,1265),(402,1261),(402,1248),(406,1232),(401,1216)]),
('ruin-scorchvale',[(491,1360),(480,1360),(463,1355),(441,1361)],8,0,[(441,1361),(433,1357),(431,1345)]),
('high-plateau',[(501,1465),(521,1465)],11,1,None),
('high-plateau',[(528,1493),(528,1540)],8,0,[(528,1540),(528,1582),(512,1582)]),
]
# cave mouths in the cliffs: mouth -> tube, all context
X=[('desert',[(1068,563),(1080,564),(1091,572),(1103,570),(1106,556),(1103,540)]),
('desert',[(1481,658),(1482,648),(1474,641),(1460,640),(1457,626),(1458,610)]),
('desert',[(1445,909),(1452,916),(1442,922),(1428,926),(1424,938),(1427,952),(1426,964),(1434,974)]),
('desert',[(1674,970),(1677,980),(1668,987),(1661,996),(1664,1006),(1675,1011),(1681,1024)]),
('desert',[(1029,1290),(1035,1300),(1026,1307),(1010,1312),(1010,1322),(1022,1328),(1045,1328)])]
pc=lambda l,w:LineString(l).buffer(w/2,cap_style='flat',join_style='mitre')
def sides(l,w,dead):
    a=[LineString(l).offset_curve(s*w/2,join_style='mitre') for s in(1,-1)]
    a=[dd(rnd(x.coords)) for x in a]
    if dead: return [a[0]+a[1][::-1]]
    return a
# ---- high plateau
plate=[(434,1424),(449,1423),(460,1426),(463,1416),(458,1409),(464,1393),(478,1388),(493,1389),(502,1393),(515,1389),(528,1392),(531,1402),(531,1414),(527,1430),(530,1441),(538,1452),(548,1455),(561,1451),(565,1460),(561,1474),(559,1484),(563,1495),(562,1514),(547,1518),(532,1515),(523,1520),(527,1532),(522,1545),(512,1550),(502,1546),(498,1532),(496,1521),(483,1518),(473,1514),(466,1518),(463,1508),(467,1494),(462,1482),(468,1467),(464,1456),(450,1453),(438,1446)]
P=Polygon(plate); shared=main.buffer(9)
plate2=P.difference(main.buffer(0.01))
print('plate/main overlap',P.intersection(main).area)
# snap plateau edge onto the Scorchvale cliff where it is that cliff
mb=main.exterior
pp=[]
for p in plate:
    q=mb.interpolate(mb.project(Point(p)))
    pp.append((q.x,q.y,1) if q.distance(Point(p))<11 else (*p,0))
idx=[i for i,p in enumerate(pp) if p[2]]; print('snapped',[ (i,tuple(map(round,pp[i][:2]))) for i in idx])
i0,i1=min(idx),max(idx)
a,b=sorted((mb.project(Point(pp[i0][:2])),mb.project(Point(pp[i1][:2]))))
from shapely.ops import substring
s1=substring(mb,a,b); s2=LineString(list(substring(mb,b,mb.length).coords)+list(substring(mb,0,a).coords)[1:])
s=min((s1,s2),key=lambda g:g.length); sc=list(s.coords)
if Point(sc[0]).distance(Point(pp[i0][:2]))>1: sc=sc[::-1]
free=[p[:2] for p in pp[i1+1:]]+[p[:2] for p in pp[:i0]]
P=Polygon(dd(rnd(sc+free))).buffer(0); print('plate valid',P.is_valid,P.area)
Pfree=[sc[-1]]+free+[sc[0]]
# floors
tp={a:[Polygon([q for q in t if q!='Z']) for t in ts] for a,ts in T.items()}
PIT=[(1085,989),(1091,989),(1091,995),(1085,995)]
tp['ruin-central'][1]=tp['ruin-central'][1].difference(Polygon(PIT))
allT=unary_union([p for v in tp.values() for p in v])
POND=[Polygon([(583,1172),(585,1166),(590,1162),(598,1159),(604,1161),(607,1165),(609,1170),(612,1171),(616,1168),(624,1165),(631,1167),(635,1172),(636,1177),(633,1181),(626,1182),(621,1180),(617,1177),(613,1180),(611,1186),(609,1194),(603,1199),(598,1198),(592,1194),(588,1188),(585,1182),(583,1177)]),
 Polygon([(887,877),(890,873),(897,871),(903,868),(904,861),(900,857),(899,853),(902,851),(906,853),(912,853),(918,851),(927,852),(931,849),(938,850),(944,853),(944,856),(937,859),(938,863),(942,866),(936,867),(930,866),(931,872),(932,879),(927,876),(923,869),(918,868),(917,874),(920,881),(916,880),(912,874),(907,872),(908,879),(910,883),(904,886),(903,890),(895,891),(890,886),(887,881)])]
print('ponds',[p.is_valid for p in POND])
def fdm(g): return ' '.join(fd(q) for q in (g.geoms if g.geom_type!='Polygon' else [g]) if q.area>8)
def fd(p): return ' '.join(d(r.coords,True) for r in [p.exterior,*p.interiors])
def big1(g): return max(g.geoms,key=lambda q:q.area) if g.geom_type!='Polygon' else g
add('desert','floor-L0','rm-f-floor_field',fdm(main.difference(allT).difference(Polygon(PIT).buffer(1)).difference(unary_union(POND))))
add('high-plateau','floor-L0','rm-f-floor_field',fd(big1(P.difference(allT))))
for a,ps in tp.items():
    for p in ps: add(a,'floor-L0','rm-f-floor_built',fd(p))
# outer low desert, as far as the game map draws it
L=np.where((np.mgrid[0:4096,0:4096][1]/2<600),11.,5.)
free_=(H<5)&V&~R
low=nd.binary_dilation(big,iterations=6)
led=nd.binary_dilation(R,iterations=16)&big
llab,ln=nd.label(nd.binary_dilation(led,iterations=10))
k=0
from shapely.geometry import MultiLineString
for i in range(1,ln+1):
    src=(llab==i)&big
    if src.sum()<700: continue
    # reach over the low land from the ledge, 56 px
    reach=src.copy()
    allow=(free_)
    reach=nd.binary_dilation(src,iterations=120,mask=allow|src)
    reach|=nd.binary_dilation(reach,iterations=14)&nd.binary_dilation(R,iterations=16)
    lim=np.zeros_like(reach)
    for x0,y0,x1,y1 in [(560,838,660,963),(680,572,885,700),(1185,630,1300,730),(1545,590,1690,740),(1518,1000,1662,1090)]: lim[y0*2:y1*2,x0*2:x1*2]=True
    reach&=lim&(nd.distance_transform_edt(~nd.binary_dilation(R,iterations=6))<92)
    F=polys(nd.gaussian_filter(reach.astype('f4'),4),tol=1.6,mina=700)
    for f in F:
        f=Polygon(rnd(f.exterior.coords)).buffer(4,join_style='mitre').difference(main); f=big1(f)
        if f.area<900: continue
        if 1170<f.bounds[0]<1200: f=big1(f.difference(Polygon(SIDE+[(1330,680),(1330,745),(1255,745),(1259,721)])).union(Polygon([(1250,716),Q,(1270,711),(1284,712),(1290,706),(1270,700),(1250,705)])).difference(main))
        k+=1; add('outer-desert','context','rm-f-floor_field',fd(f),covered='no'); print('fringe',k,[round(v) for v in f.bounds],round(f.area))
        # its sides: where high ground stands beside it
        hi=(~free_)&~R&~big
        side=[]
        ring=list(f.exterior.coords)
        flags=[]
        for x,y in ring:
            xi,yi=int(x*2),int(y*2); w=hi[max(0,yi-9):yi+10,max(0,xi-9):xi+10]
            flags.append(w.mean()>.12 and main.distance(Point(x,y))>.5)
        cur=[];segs=[]
        for q,fl in zip(ring,flags):
            if fl: cur.append(q)
            else:
                if len(cur)>1: segs.append(cur)
                cur=[]
        if len(cur)>1: segs.append(cur)
        if len(segs)>1 and segs[0][0]==ring[0] and segs[-1][-1]==ring[-1]: segs[0]=segs.pop()+segs[0][1:]
        for sg in segs:
            if LineString(sg).length<14: continue
            for e in (0,-1):
                q=mb.interpolate(mb.project(Point(sg[e])))
                if q.distance(Point(sg[e]))<14: sg.insert(0,(q.x,q.y)) if e==0 else sg.append((q.x,q.y))
            if any(1255<q[0]<1306 and 684<q[1]<740 for q in sg): sg=SIDE
            add('outer-desert','walls','rm-s-wall',d(sg))
# covered ways and ways past the exits
for a,l,w,dead,ctx in C:
    add(a,'floor-L0','rm-f-paper',d(pc(l,w).exterior.coords,True))
    for s_ in sides(l,w,dead): add(a,'walls','rm-s-trail',d(s_))
    if ctx: add(a,'context','rm-f-paper',d(pc(ctx,w).exterior.coords,True),covered='yes')
    if ctx:
        for s_ in sides(ctx,w,0): add(a,'walls','rm-s-trail',d(s_))
hill=main.union(P)
MOUTH={0:([(1064,561),(1068,560)],[(1068,563),(1069,560),(1075,558),(1081,559)],[(1084,562),(1092,567),(1099,566),(1101,556),(1099,541)],[(1107,539),(1111,556),(1106,574),(1090,576),(1078,568),(1070,568),(1066,570)]),
2:([(1444,905),(1454,908)],[(1456,913),(1457,917),(1453,921)],[(1444,926),(1432,930),(1429,938),(1432,952),(1431,962),(1438,971)],[(1430,977),(1421,965),(1422,952),(1419,938),(1425,922),(1440,918),(1446,914),(1444,909)]),
3:([(1668,969),(1674,965)],[(1677,969),(1681,973),(1682,979),(1679,985)],[(1671,991),(1666,997),(1668,1002),(1678,1007),(1685,1022)],[(1677,1026),(1672,1014),(1660,1009),(1657,994),(1664,984),(1672,977),(1670,973)])}
for n_,(a,l) in enumerate(X): 
    g=(Polygon(sum(MOUTH[n_],[])).buffer(0) if n_ in MOUTH else pc(l,9)).difference(main); g=big1(g)
    add(a,'context','rm-f-floor_field',d(g.exterior.coords,True),covered='yes')
# two caves that stay on this map
CV=[('high-plateau',[(454,1410),(460,1424),(457,1433),(446,1435),(434,1438),(430,1450),(432,1470),(440,1483),(452,1490),(456,1502),(457,1512),(468,1507)],8,0),
    ('desert',[(772,1484),(779,1493),(768,1499),(752,1503),(752,1517)],8,0)]
cvp=[]
for i,(a,l,w,dead) in enumerate(CV):
    g=pc(l,w); cvp.append(g); hill=main.union(P) if i else main.union(P.intersection(box(400,1480,600,1600)))
    add(a,'floor-L0','rm-f-paper',d(big1(g.difference(hill)).exterior.coords,True))
    for s_ in ([sides(l,w,1)] if i==1 else [sides(l,w,0)])[0]:
        q=LineString(s_).difference(hill)
        for h in ([q] if q.geom_type=='LineString' else q.geoms):
            if h.length>6: add(a,'walls','rm-s-trail',d(h.coords))
openings=unary_union([pc(l,9).buffer(.3) for a,l in X]+[g.buffer(.3) for g in cvp])
# cliffs
def lines(area,g,cls='rm-s-wall',op=openings):
    g=g.difference(op); gs=[g] if g.geom_type=='LineString' else list(g.geoms)
    from shapely.ops import linemerge
    if len(gs)>1:
        m=linemerge(gs); gs=[m] if m.geom_type=='LineString' else list(m.geoms)
    for h in gs:
        if h.length>5: add(area,'walls',cls,d(h.coords,h.is_ring))
lines('desert',LineString(main.exterior.coords))
for i in main.interiors:
    if Polygon(i).equals(rock) or Polygon(i).intersects(rock): continue
    lines('desert',LineString(i.coords))
lines('high-plateau',LineString(Pfree),op=cvp[0].intersection(box(440,1495,480,1530)).buffer(.3))
add('revelation-rock','walls','rm-s-wall',d(rock.exterior.coords,True))
# ruin walls, open at the covered ways that start on them
cu=unary_union([pc(l,3.6 if (l[0]==(1104,818)) else w) for a,l,w,dd_,c in C])
for a,ts in T.items():
    for t in ts:
        ring=t[-1]=='Z'; c=[q for q in t if q!='Z']; c=c+[c[0]] if ring else c
        lines(a,LineString(c),'rm-s-wall_built',unary_union([pc(l,w+(3 if w==8 and l[0]!=(1104,818) else 0)) for aa,l,w,_,_ in C if aa==a]))
add('ruin-central','walls','rm-s-detail',d([(1076,980),(1100,980),(1100,1004),(1076,1004)],True))
add('ruin-central','walls','rm-s-wall_built',d(PIT,True),id='wall-ta1606',pit=1)
RD=[l for l in open('scratch/ridges.txt').read().split('\n') if l.strip()]
for l in RD:
    p=[tuple(map(int,q.split(','))) for q in l.split()]
    add('revelation-rock','walls','rm-s-wall',d(p))
names={'desert':'Western Altepa Desert','outer-desert':'Outer desert','revelation-rock':'Revelation Rock','high-plateau':'High plateau','ruin-west':'West ruin','ruin-northwest':'Northwest ruin','ruin-central':'Central ruin','ruin-southeast':'Southeast ruin','ruin-south':'South ruin','ruin-scorchvale':'Scorchvale ruin'}
s=open('drawing.svg').read(); head=s[:s.index('</defs>')+8]
order=['outer-desert','desert','high-plateau','revelation-rock']+[k for k in names if k.startswith('ruin')]
for n_,(_,e,_,_) in MOUTH.items():
    a0=f'd="M{e[0][0]} {e[0][1]} L'; hit=[i for i,x in enumerate(out['desert']) if a0 in x and 'rm-s-wall"' in x]
    print('mouth',n_,len(hit))
    for i in hit: out['desert'][i]=out['desert'][i].replace(a0,'d="M'+' L'.join(f'{x} {y}' for x,y in e[::-1])+' L')
body=''.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(out[k])+'\n</g>\n' for k in order)
open('out/drawing.svg','w').write(head+body+'</svg>\n')
print('elements',cnt[0])

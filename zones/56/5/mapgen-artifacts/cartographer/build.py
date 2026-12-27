import json,re
from shapely.geometry import Polygon,LineString,box,Point,MultiPolygon
from shapely.ops import unary_union,substring
d=json.load(open('walkable.geojson'))
f=next(f for f in d['features'] if f['properties'].get('piece')==0)
g=f['geometry'];pol=g['coordinates'] if g['type']=='Polygon' else g['coordinates'][0]
P=Polygon(pol[0])
isl=[Polygon(r) for r in pol[1:]]
def smooth(p,b=1.3,t=1.0):
    q=p.buffer(-b,join_style=2).buffer(2*b,join_style=2).buffer(-b,join_style=2)
    if q.geom_type!='Polygon': q=max(q.geoms,key=lambda a:a.area)
    return Polygon(q.exterior).simplify(t)
P=P.buffer(0)
if P.geom_type!='Polygon': P=max(P.geoms,key=lambda a:a.area)
P=smooth(P,1.5,1.4)
# the arena's south wall behind the rock heap is floor of level 1
P=unary_union([P,Polygon([(1005,1130),(1048,1130),(1047,1133),(1037,1133),(1031,1138),(1011,1137)])])
# the four mouths, cut square where the data flares: name, half plane to drop, two ends, way beyond
M={'n':(box(900,800,960,834),(921,834),(935,834),(0,-34)),
   'w':(box(800,1100,836,1140),(836,1127),(836,1113),(-34,0)),
   'e':(box(1148,1095,1172,1140),(1148,1112),(1148,1126),(34,0)),
   'x':(box(1211,850,1230,880),(1211,857),(1211,871),(34,0))}
plugs={'n':Polygon([(921,834),(935,834),(938,842),(919,842)]),'w':Polygon([(836,1127),(836,1113),(842,1114),(842,1131)]),
 'e':Polygon([(1148,1112),(1148,1126),(1138,1125),(1142,1113)]),'x':Polygon([(1211,857),(1211,871),(1208,877),(1204,877),(1204,852),(1209,853)])}
for k,(b,a,c,v) in M.items(): P=P.difference(b)
P=unary_union([P]+list(plugs.values()))
if P.geom_type!='Polygon': P=max(P.geoms,key=lambda a:a.area)
def rnd(c):
    o=[]
    for x,y in c:
        q=(round(x),round(y))
        if not o or o[-1]!=q:o.append(q)
    return o
ends=[p for m in M.values() for p in (m[1],m[2])]
ring=rnd(Polygon(P.exterior).simplify(1.2).exterior.coords)[:-1]
def putin(ring,p):
    if p in ring:return ring
    n=min(range(len(ring)),key=lambda i:LineString([ring[i],ring[(i+1)%len(ring)]]).distance(Point(p)))
    return ring[:n+1]+[p]+ring[n+1:]
for e in ends: ring=putin(ring,e)
# drop points crowding an end of a mouth
keep=[]
for q in ring:
    if q in ends or all((q[0]-e[0])**2+(q[1]-e[1])**2>14 for e in ends): keep.append(q)
ring=keep
ring=[q for q in ring if not (917<=q[0]<=920 and 834<=q[1]<=846)]
def snapring(q):  # nearest vertex if near, else a new vertex on the ring
    global ring
    v=min(ring,key=lambda r:(r[0]-q[0])**2+(r[1]-q[1])**2)
    if (v[0]-q[0])**2+(v[1]-q[1])**2<=6:return v
    L=LineString(ring+ring[:1]);s=L.interpolate(L.project(Point(q)));s=(round(s.x),round(s.y));ring=putin(ring,s);return s
def path(c,close=False): return 'M'+' L'.join('%d,%d'%p for p in c)+(' Z' if close else '')
rot={'nw':lambda x,y:(x,y),'ne':lambda x,y:(1983-y,x-53),'se':lambda x,y:(2048-x,2048-y),'sw':lambda x,y:(65+y,2101-x)}
G={k:[] for k in ('arena','north-west-caves','north-east-caves','south-east-caves','south-west-caves')}
full={'nw':'north-west-caves','ne':'north-east-caves','se':'south-east-caves','sw':'south-west-caves'}
def add(a,layer,cls,dd,id='auto',x=''): G[a].append((id,cls,layer,dd,x))
# ledges
island=rnd(smooth(max(isl,key=lambda a:a.area),1.5,1.4).exterior.coords)[:-1]
def islsnap(q):
    global island
    L0=LineString(island+island[:1]);v=min(island,key=lambda r:Point(r).distance(Point(q)))
    if Point(v).distance(Point(q))<=2.5:return v
    s=L0.interpolate(L0.project(Point(q)));s=(round(s.x),round(s.y));island=putin(island,s);return s
arenaN=[snapring((973,963)),(986,962),(993,965),(996,980),(1006,984),(1018,987),(1027,984),(1032,986),(1033,993),(1028,1004)]
bE=[(1028,1004),(1028,1044)]
eastN=[(1028,1044),(1033,1050),(1039,1050),(1045,1043),(1048,1037),(1060,1034),(1069,1028),islsnap((1075,1028))] 
westS=[snapring((976,1020)),(989,1014),(1001,1011),(1004,1004),(1010,999),(1015,998),(1020,1004)]
bW=[(1020,1004),(1020,1044)]
eastS=[(1020,1044),(1015,1055),(1018,1063),(1021,1064),(1030,1062),(1042,1065),(1052,1067),(1053,1080),(1062,1086),snapring((1075,1085))]

for n,c in (('wall-auto',arenaN),('',eastN),('',westS),('',eastS)): add('arena','walls','rm-s-wall',path(c),'ledge-auto')
for c in (bE,bW): add('arena','walls','rm-s-wall_built',path(c),'ledge-auto')
add('arena','floor-L1','rm-f-floor_built',path([(1020,1004),(1028,1004),(1028,1044),(1020,1044)],True))
for k,r in rot.items():
    c=[r(*p) for p in [(987,888),(986,877),(985,867),(992,864),(992,858),(979,858),(978,866)]]
    c[0]=min(island,key=lambda t:Point(t).distance(Point(1096,933))) if k=='ne' else snapring(c[0]); add(full[k],'walls','rm-s-wall',path(c),'ledge-auto')
# pits (water): rims open where the bank or the bridge closes them; hole in the floor all round
pits=[([(1018,987),(1018,977),(1009,974),(1002,960),(1003,955),(1014,951),(1019,939),(1027,938),(1034,951),(1045,955),(1046,962),(1034,968),(1027,978),(1027,984)],1),
 ([(1021,1064),(1020,1073),(1015,1080),(1002,1086),(1003,1093),(1014,1096),(1018,1106),(1024,1109),(1031,1107),(1034,1096),(1044,1094),(1046,1088),(1041,1077),(1033,1073),(1030,1062)],1),
 ([(1002,1029),(1003,1020),(1008,1020),(1018,1024),(1020,1030),(1020,1043),(1013,1036),(1008,1032)],0),
 ([(1028,1007),(1036,1012),(1046,1022),(1045,1028),(1034,1025),(1028,1018)],1)]
holes=[island]
for i,(c,o) in enumerate(pits):
    holes.append(c)
    if i==2:
        add('arena','walls','rm-s-wall',path(c[:5])); add('arena','walls','rm-s-wall',path(c[5:]))
    else: add('arena','walls','rm-s-wall',path(c))
boulder=[(1002,1029),(1008,1032),(1010,1039),(1008,1045),(1002,1048),(996,1045),(994,1039),(997,1033)]
heap=[(1019,1113),(1027,1112),(1033,1118),(1032,1125),(1026,1129),(1019,1127),(1016,1120)]
for c in (island,boulder,heap): add('arena','walls','rm-s-wall',path(c,True))
holes+=[boulder,heap]
# pillars: the four rock groups of the NW cave, turned
def area_of(x,y):
    return full[('n' if y<1024 else 's')+('w' if x<1024 else 'e')]
for q in isl:
    b=q.bounds;w=max(b[2]-b[0],b[3]-b[1]);x,y=q.centroid.x,q.centroid.y
    if q.area>200 or q.area<33 or 960<x<1090: continue
    c=rnd(q.simplify(1.0 if q.area<100 else 1.5).exterior.coords)[:-1]
    holes.append(c); add(area_of(x,y),'walls','rm-s-wall',path(c,True))
# storage decks with their flights
decks=[('nw',[(838,845),(855,845),(855,864),(847,864)],[(838,872),(856,872)],(847,864,856,872),(838,845,855,864),(838,864,847,872))]
def fix(q):  # the wall's corner goes to the deck's edge, so that the edge stays square
    global ring
    v=min(ring,key=lambda r:Point(r).distance(Point(q)))
    if Point(v).distance(Point(q))<=3: ring[ring.index(v)]=q; return q
    L0=LineString(ring+ring[:1]);s=L0.interpolate(L0.project(Point(q)));h=abs(A_dir[1])
    s=(round(s.x),q[1]) if h==0 else (q[0],round(s.y)); ring=putin(ring,s); return s
A_dir=(1,0)
def deck(a,A,B,poly):
    global A_dir
    A=[A[0]]+A[1:];A_dir=(A[1][0]-A[0][0],A[1][1]-A[0][1]);A[0]=fix(A[0])
    A_dir=(B[1][0]-B[0][0],B[1][1]-B[0][1]);B=[fix(B[0])]+B[1:]
    add(a,'walls','rm-s-wall_built',path(A),'ledge-auto');add(a,'walls','rm-s-wall_built',path(B),'ledge-auto')
    deckp.append((a,poly))
deckp=[]
N,E,S,W='north-west-caves','north-east-caves','south-east-caves','south-west-caves'
deck(N,[(838,845),(855,845),(855,864),(847,864)],[(839,872),(856,872)],[(830,845),(855,845),(855,864),(856,864),(856,872),(830,872)])
deck(N,[(889,845),(874,845),(874,864),(882,864)],[(890,872),(872,872)],[(895,845),(874,845),(874,864),(872,864),(872,872),(895,872)])
deck(E,[(1158,845),(1174,845),(1174,864),(1166,864)],[(1159,872),(1176,872)],[(1150,845),(1174,845),(1174,864),(1176,864),(1176,872),(1150,872)])
deck(W,[(839,1203),(855,1203),(855,1184),(847,1184)],[(838,1176),(857,1176)],[(830,1203),(855,1203),(855,1184),(857,1184),(857,1176),(830,1176)])
deck(W,[(890,1203),(873,1203),(873,1184),(882,1184)],[(889,1176),(872,1176)],[(895,1203),(873,1203),(873,1184),(872,1184),(872,1176),(895,1176)])
deck(S,[(1203,1158),(1203,1174),(1184,1174),(1184,1167)],[(1176,1159),(1176,1176)],[(1203,1150),(1203,1174),(1184,1174),(1184,1176),(1176,1176),(1176,1150)])
deck(S,[(1203,1210),(1203,1194),(1184,1194),(1184,1201)],[(1176,1210),(1176,1192)],[(1203,1220),(1203,1194),(1184,1194),(1184,1192),(1176,1192),(1176,1220)])
R=Polygon(ring); assert R.is_valid,'ring'
for a,p in deckp:
    q=Polygon(p).intersection(R)
    if q.geom_type!='Polygon': q=max(q.geoms,key=lambda t:t.area)
    add(a,'floor-L1','rm-f-floor_built',path(rnd(q.exterior.coords)[:-1],True))
# floor: one piece
add('arena','floor-L0','rm-f-floor_field',' '.join([path(ring,True)]+[path(h,True) for h in holes]),'floor-auto','fill-rule="evenodd"')
# context past the mouths, and the rim from mouth to mouth
who={'n':N,'x':E,'e':S,'w':W}
for k,(b,a,c,v) in M.items():
    add(who[k],'context','rm-f-floor_field',path([a,c,(c[0]+v[0],c[1]+v[1]),(a[0]+v[0],a[1]+v[1])],True))
I=ring.index
pairs=[(M[k][1],M[k][2]) for k in M]
gap={frozenset(p) for p in pairs}
ss=I((935,834)); r2=ring[ss:]+ring[:ss]
cur=[r2[0]];runs=[]
for i in range(1,len(r2)+1):
    q=r2[i%len(r2)]
    if frozenset((cur[-1],q)) in gap: runs.append(cur);cur=[q]
    else: cur.append(q)
if len(cur)>1: runs.append(cur)
runs=[r for r in runs if len(r)>1]
print('ring',len(ring),'runs',[(r[0],r[-1],len(r)) for r in runs])
for r in runs:
    x,y=r[len(r)//2]; add(area_of(x,y),'walls','rm-s-wall',path(r))
svg=open('drawing.svg').read();head=svg[:svg.index('</defs>')+7]
n={};o=[head]
order={'context':0,'floor-L0':1,'floor-L1':2,'walls':3}
for a,items in G.items():
    o.append('<g id="%s" data-name="%s">'%(a,a.replace('-',' ').capitalize()))
    for id,cls,layer,dd,x in sorted(items,key=lambda t:order[t[2]]):
        kind='floor' if layer!='walls' else ('ledge' if id.startswith('ledge') else 'wall')
        n[kind]=n.get(kind,0)+1
        o.append('<path id="%s-%d" class="%s" data-layer="%s" %sd="%s"/>'%(kind,n[kind],cls,layer,x+' ' if x else '',dd))
    o.append('</g>')
open('out/drawing.svg','w').write('\n'.join(o+['</svg>',''] ))

import re
from shapely.geometry import box, LineString, MultiLineString
from shapely.ops import unary_union, linemerge
B=lambda x0,y0,x1,y1: box(x0,y0,x1,y1)
F=unary_union([B(*r) for r in [
(643,568,661,833),(643,815,748,833),(748,804,812,844),(760,792,800,856),(771,850,789,961),(771,943,875,961),
(875,919,941,985),(899,815,917,919),(899,815,1003,833),(1003,791,1069,857),(1027,696,1045,791),
(1069,815,1149,833),(1131,791,1149,833),(1131,791,1197,809),(1179,791,1197,823),
(1163,839,1293,937),(1179,823,1277,953),
(1131,919,1163,937),(1131,919,1149,985),(1131,967,1173,985),(1293,919,1325,937),(1307,919,1325,985),(1283,967,1325,985),
(1155,967,1173,1193),(1283,967,1301,1047),(1259,1047,1325,1113),(1283,1113,1301,1193),
(1283,1175,1325,1193),(1307,1175,1325,1241),(1293,1223,1325,1241),(1131,1175,1173,1193),(1131,1175,1149,1241),(1131,1223,1163,1241),
(1163,1223,1293,1321),(1179,1207,1277,1337),(1068,1327,1149,1345),(1131,1327,1149,1369),(1131,1351,1197,1369),(1179,1337,1197,1369),
(941,943,1045,961),(1027,943,1045,1048),(1004,1060,1068,1100),(1016,1048,1056,1112),(1068,1071,1155,1089),
(652,1071,1004,1089),(747,1047,813,1113),
(1027,1112,1045,1217),(941,1199,1045,1217),(875,1175,941,1241),(771,1199,875,1217),(771,1199,789,1304),
(748,1316,812,1356),(760,1304,800,1368),(643,1327,748,1345),(643,1327,661,1592),
(899,1241,917,1345),(899,1327,1004,1345),(1004,1316,1068,1356),(1016,1304,1056,1368),(1027,1368,1045,1464)]])
holes=[[(1180,1240),(1196,1240),(1196,1224),(1220,1224),(1220,1264),(1180,1264)],
[(1236,1224),(1260,1224),(1260,1240),(1276,1240),(1276,1264),(1236,1264)],
[(1180,1280),(1220,1280),(1220,1320),(1196,1320),(1196,1304),(1180,1304)],
[(1236,1280),(1276,1280),(1276,1304),(1260,1304),(1260,1320),(1236,1320)]]
hid=['wall-t70f1d','wall-t4b015','wall-t4d3ee','wall-t9a5c7']
from shapely.geometry import Polygon
F=F.difference(unary_union([Polygon(h) for h in holes]))
rooms={ # id: (name, rects)
'north-gate':('North Gate',[(620,568,684,624)]),
'north-crossing':('North Crossing',[(596,640,708,752)]),
'northwest-bend':('Northwest Bend',[(620,768,684,856),(684,792,708,856)]),
'northwest-platform':('Northwest Platform',[(724,768,836,880)]),
'west-bend-north':('West Bend, North',[(748,896,812,984),(812,920,836,984)]),
'north-chamber-west':('North Chamber, West',[(852,896,964,1008)]),
'north-bend':('North Bend',[(876,792,964,856),(876,792,940,880)]),
'north-chamber-east':('North Chamber, East',[(980,768,1092,880)]),
'northeast-gate':('Northeast Gate',[(1004,696,1068,752)]),
'north-hall':('North Hall',[(1108,768,1348,1008)]),
'center-bend-north':('Centre Bend, North',[(980,920,1068,984),(1004,920,1068,1008)]),
'center-platform':('Centre Platform',[(980,1024,1092,1136)]),
'center-tunnel':('Centre Tunnel',[(852,1048,964,1112)]),
'west-chamber':('West Chamber',[(724,1024,836,1136)]),
'west-gate':('West Gate',[(652,1048,708,1112)]),
'east-junction':('East Junction',[(1132,1024,1196,1136),(1108,1048,1132,1112)]),
'east-chamber':('East Chamber',[(1236,1024,1348,1136)]),
'south-hall':('South Hall',[(1108,1152,1348,1392)]),
'center-bend-south':('Centre Bend, South',[(980,1176,1068,1240),(1004,1152,1068,1240)]),
'south-chamber-west':('South Chamber, West',[(852,1152,964,1264)]),
'west-bend-south':('West Bend, South',[(748,1176,836,1240),(748,1176,812,1264)]),
'southwest-platform':('Southwest Platform',[(724,1280,836,1392)]),
'southwest-bend':('Southwest Bend',[(620,1304,708,1368),(620,1304,684,1392)]),
'south-crossing':('South Crossing',[(596,1408,708,1520)]),
'southwest-gate':('Southwest Gate',[(620,1536,684,1592)]),
'south-bend':('South Bend',[(876,1280,940,1368),(940,1304,964,1368)]),
'southeast-platform':('Southeast Platform',[(980,1280,1092,1392)]),
'southeast-gate':('Southeast Gate',[(1004,1408,1068,1464)])}
necks=[(636,624,668,640),(636,752,668,768),(708,808,724,840),(764,880,796,896),(836,936,852,968),(892,880,924,896),(964,808,980,840),
(1020,752,1052,768),(1092,808,1108,840),(1148,1008,1180,1024),(1276,1008,1308,1024),(1092,1064,1108,1096),(1148,1136,1180,1152),(1276,1136,1308,1152),
(1092,1320,1108,1352),(1020,1392,1052,1408),(964,1320,980,1352),(892,1264,924,1280),(836,1192,852,1224),(764,1264,796,1280),(708,1320,724,1352),
(636,1392,668,1408),(636,1520,668,1536),(964,1192,980,1224),(1020,1136,1052,1152),(1020,1008,1052,1024),(964,936,980,968),(964,1064,980,1096),(836,1064,852,1096),(708,1064,724,1096)]
C=unary_union([B(*r) for _,rs in rooms.values() for r in rs]+[B(*r) for r in necks])
assert C.geom_type=='Polygon' and C.buffer(1).contains(F), (C.geom_type,F.difference(C).bounds)
gates=[('north-gate',(643,536,661,568)),('northeast-gate',(1027,664,1045,696)),('west-gate',(620,1071,652,1089)),('southwest-gate',(643,1592,661,1624)),('southeast-gate',(1027,1464,1045,1496))]
ends=unary_union([B(*r) for _,r in gates])
br=[('north-crossing',687,705),('south-crossing',1455,1473)]
bridge_open=unary_union([B(x-1,y0,x+1,y1) for _,y0,y1 in br for x in(596,708)])
outer=C.boundary.difference(ends).difference(bridge_open)
polys=[F] if F.geom_type=='Polygon' else list(F.geoms); assert len(polys)==1
hs=unary_union([Polygon(h).boundary for h in holes])
edge=F.boundary.difference(ends).difference(hs.buffer(.01))
fmt=lambda v:'%d'%round(v)
def dl(ls):
    c=list(ls.simplify(0).coords); closed=c[0]==c[-1]
    if closed:
        c=c[:-1]
        i=next(i for i in range(len(c)) if (c[i][0]-c[i-1][0])*(c[(i+1)%len(c)][1]-c[i][1])!=(c[i][1]-c[i-1][1])*(c[(i+1)%len(c)][0]-c[i][0]))
        c=c[i:]+c[:i]
    return 'M'+' L'.join(fmt(x)+','+fmt(y) for x,y in c)+(' Z' if closed else '')
def lines(g):
    if g.is_empty: return []
    if g.geom_type=='GeometryCollection': g=MultiLineString([x for x in g.geoms if x.length>0 and 'Line' in x.geom_type])
    if g.geom_type=='MultiLineString': g=linemerge(g)
    return [g] if g.geom_type=='LineString' else [l for l in g.geoms if l.length>.5]
traced=[]
for m in re.finditer(r'<path id="wall-(t\w+)".*? d="([^"]+)"',open('walls.svg').read()):
    p=[tuple(map(float,a.split(','))) for a in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    if m[2].endswith('Z'): p.append(p[0])
    traced.append((m[1],LineString(p)))
W=[];O=[]
for a,(n,rs) in rooms.items():
    x0,y0,x1,y1=unary_union([B(*r) for r in rs]).bounds; cell=B(x0-8,y0-8,x1+8,y1+8)
    fl=F.intersection(cell); fl=[fl] if fl.geom_type=='Polygon' else list(fl.geoms)
    O.append((a,n,[]))
    for p in fl:
        d=dl(p.exterior)+''.join(' '+dl(i) for i in p.interiors)
        O[-1][2].append('<path id="floor-%s" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="%s"/>'%(a,d))
    for g,k in((outer,'wall'),(edge,'ledge')):
        for l in lines(g.intersection(cell)): W.append([len(O)-1,k,l,None])
used=set(hid_[5:] for hid_ in hid)
c=sorted(((l.intersection(t.buffer(4)).length,i,tid) for i,(_,_,l,_) in enumerate(W) for tid,t in traced if t.length>40),reverse=True)
for s,i,tid in c:
    if s>20 and W[i][3] is None and tid not in used: W[i][3]=tid; used.add(tid)
n=0
for e in W:
    if e[3] is None: n+=1; e[3]=str(n)
    oi,k,l,tid=e
    O[oi][2].append('<path id="%s-%s" class="rm-s-wall_built" data-layer="walls" d="%s"/>'%(k,tid,dl(l)))
D={a:s for a,_,s in O}
for a,r in gates:
    D[a].append('<path id="way-%s" class="rm-f-floor_built" data-layer="context" data-covered="yes" d="M%d,%d L%d,%d L%d,%d L%d,%d Z"/>'%(a,r[0],r[1],r[2],r[1],r[2],r[3],r[0],r[3]))
for h,i in zip(holes,hid):
    D['south-hall'].append('<path id="%s" class="rm-s-wall_built" data-layer="walls" PIT d="%s"/>'%(i.replace('wall','ledge'),dl(Polygon(h).exterior)))
for a,y0,y1 in br:
    s=D[a]; R='M%d,%d L%d,%d L%d,%d L%d,%d Z'; q=lambda x0,x1:R%(x0,y0,x1,y0,x1,y1,x0,y1)
    s.append('<path id="floor-%s-bridge" class="rm-f-floor_built" data-layer="floor-L1" d="%s"/>'%(a,q(596,708)))
    s.append('<path id="way-%s-west" class="rm-f-floor_built" data-layer="context" d="%s"/>'%(a,q(564,596)))
    s.append('<path id="way-%s-east" class="rm-f-floor_built" data-layer="context" d="%s"/>'%(a,q(708,740)))
    for e,y in(('north',y0),('south',y1)):
        s.append('<path id="wall-%s-bridge-%s" class="rm-s-wall_built" data-layer="walls" d="M596,%d L708,%d"/>'%(a,e,y,y))
import sys,itertools
cnt=itertools.count(1); w=itertools.count(n+1)
O=[(a,nm,[re.sub(r'id="wall-[a-z]+-crossing-bridge-\w+"',lambda m:'id="wall-%d"'%next(w),re.sub(r'id="(floor|way)-[^"]*"',lambda m:'id="floor-%d"'%next(cnt),x)) for x in s]) for a,nm,s in O]
pit='data-pit="1" ' if 'pit' in sys.argv else ''
body='\n'.join('<g id="%s" data-name="%s">\n%s\n</g>'%(a,nm,'\n'.join(s)) for a,nm,s in O).replace('PIT ',pit)
src=open('drawing.svg').read()
open('out/drawing.svg','w').write(src.replace('</svg>',body+'\n</svg>'))
print(n,'without traced id of',len(W))

ids=[]
for (a,y0,y1) in br:
    for oi,k,l,tid in W:
        if O[oi][0]==a and k=='ledge' and l.intersects(B(630,y0,675,y1)): ids.append('ledge-'+tid)
print(' '.join(ids))

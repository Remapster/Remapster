"""Draws out/drawing.svg from the repeated modules of the map, placed at their measured positions."""
import re
from shapely.geometry import Polygon, LineString, MultiLineString, box
from shapely.ops import unary_union, linemerge
from shapely.affinity import affine_transform as aff
P,L=Polygon,LineString
floors=[];parts=[];ledges=[];pits=[];bridges=[];hidden=[]
def put(m,f=(),w=(),l=(),p=()):
    floors.extend(aff(x,m) for x in f); parts.extend(aff(x,m) for x in w)
    ledges.extend(aff(x,m) for x in l); pits.extend(aff(x,m) for x in p)
def at(x,y,a=1,b=0,c=0,d=1): return (a,b,c,d,x,y)
R7=lambda x0,y0,x1,y1: box(min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1))
# --- modules, in local px
corner=P([(-29,-19),(-19,-29),(19,-29),(22,-26),(22,7),(7,7),(7,22),(-26,22),(-29,19)])
corner_l=[L([(22,-16),(11,-16)]),L([(11,-7),(-2,-7),(-7,-2),(-7,11)]),L([(-16,11),(-16,22)])]
octa=P([(-7,-14),(7,-14),(14,-7),(14,7),(7,14),(-7,14),(-14,7),(-14,-7)])
q4=[(4,14),(7,17),(10,17),(17,10),(17,7),(14,4)]
lobes=q4+[(x,-y) for x,y in q4[::-1]]+[(-x,-y) for x,y in q4]+[(-x,y) for x,y in q4[::-1]]
def tower(x,y,m):
    """west tower: junction east, chamber west, arm south, stub north; m turns it"""
    a,b,c,d=m; M=at(x,y,a,b,c,d); f=[];w=[];l=[]
    for sx in(1,-1):
        for sy in(1,-1):
            k=(sx,0,0,sy,-64*sx,-64*sy)
            f.append(aff(corner,k)); l+= [aff(q,k) for q in corner_l]
            f.append(aff(box(7,7,29,29),k))           # small room, its two doors
            w+= [aff(q,k) for q in (L([(7,7),(7,14)]),L([(7,24),(7,29)]),L([(7,7),(14,7)]),L([(24,7),(29,7)]))]
    north=P([(-29,-57),(-29,-79),(-22,-87),(-7,-87),(-7,-96),(7,-96),(7,-87),(22,-87),(29,-79),(29,-57),(16,-57),(9,-61),(9,-66),(-9,-66),(-9,-61),(-16,-57)])
    f.append(north)
    south=P([(-29,57),(-29,79),(-22,87),(22,87),(29,79),(29,57),(16,57),(9,61),(9,66),(-9,66),(-9,61),(-16,57)])
    f+= [south,box(-7,86,7,118),P([(-7,118),(-18,133),(-8,151),(8,151),(18,133),(7,118)])]
    for s in(1,-1):                                   # passages between the corners and the side rooms
        f+= [R7(-42,71*s,-29,57*s),R7(42,71*s,29,57*s),R7(-71,42*s,-57,29*s),R7(71,42*s,57,14*s)]
    f.append(P([(-71,-29),(-48,-29),(-41,-22),(-41,22),(-48,29),(-71,29)]))
    f.append(box(-93,-10,-65,10))
    for s in(1,-1): w.append(L([(-71,10*s),(-65,10*s),(-65,5*s)]))
    f+= [aff(octa,at(64,0)),box(-42,-7,-28,7),box(28,-7,51,7)]
    f.append(P([(-29,-19),(-19,-29),(19,-29),(29,-19),(29,19),(19,29),(-19,29),(-29,19)]))
    put(M,f,w,l,[P(lobes)])
tower(512,960,(1,0,0,1)); tower(1536,960,(-1,0,0,-1)); tower(1024,576,(0,-1,1,0))
tower(768,1536,(0,1,-1,0)); tower(1280,1536,(0,1,-1,0))
# --- the two halves of the middle
def seg_gap(a,b,gap):  # a wall from a to b with an opening of +-gap round its middle
    (x0,y0),(x1,y1)=a,b; mx,my=(x0+x1)/2,(y0+y1)/2
    if x0==x1: return [L([a,(x0,my-gap)]),L([(x0,my+gap),b])]
    return [L([a,(mx-gap,y0)]),L([(mx+gap,y0),b])]
I=at(0,0); E=at(2048,0,-1)
two=P([(-29,-18),(-22,-26),(22,-26),(29,-18),(29,18),(22,26),(-22,26),(-29,18)])
two_l=[L([(-10,-16),(29,-16)]),L([(-29,-7),(-7,-7),(-7,7),(-13,7)]),L([(29,7),(7,7),(7,-7),(13,-7)]),L([(10,16),(-29,16)])]
for S in(I,E):
    f=[];w=[];l=[]
    for (x,y,sy) in((832,960,1),(960,896,1),(832,1216,-1)):
        k=(1,0,0,sy,x,y); f.append(aff(corner,k)); l+=[aff(q,k) for q in corner_l]
    for x,y in((960,960),(832,1024),(960,1024),(960,1152),(960,1216),(896,1088),(896,1152)): f.append(aff(octa,at(x,y)))
    for y in(1024,1216): f.append(aff(two,at(896,y))); l+=[aff(q,at(896,y) if S is I else at(896,y,-1)) for q in two_l]  # east: turned the same way as west
    for k in(I,(1,0,0,-1,0,2240)):                    # round-cornered room with its high platform; the second is upside down
        f+=[aff(q,k) for q in(P([(867,938),(874,931),(918,931),(925,938),(925,967),(867,967)]),box(867,967,889,988),box(903,967,925,988),box(889,967,903,999))]
        w+=[aff(q,k) for q in(L([(867,967),(889,967),(889,975)]),L([(889,983),(889,988)]),L([(925,967),(903,967),(903,975)]),L([(903,983),(903,988)]))]
        l.append(aff(L([(886,967),(886,950),(906,950),(906,967)]),k))
    def H(x0,x1,y): f.append(box(x0,y-7,x1,y+7))
    def V(y0,y1,x): f.append(box(x-7,y0,x+7,y1))
    def neck(x0,x1,y): f.append(box(x0,y-4,x1,y+4))
    H(853,868,960);H(924,947,960);H(973,993,960);H(981,993,896);V(917,947,960);V(973,1011,960);V(981,1011,832)
    H(783,819,1024);H(845,868,1024);H(924,947,1024);V(1037,1057,832);V(1183,1195,832)
    H(864,883,1088);H(909,928,1088);H(864,883,1152);H(909,947,1152);V(1165,1203,960)
    H(853,868,1216);H(924,947,1216);H(973,993,1216)
    H(847,868,1280);H(924,993,1280)
    V(1049,1075,896);V(1101,1139,896);V(1165,1191,896)
    for y in(896,960,1216,1280): neck(992,1003,y)
    for y in(1088,1152): neck(853,865,y); neck(800,811,y)
    f.append(P([(810,1061),(815,1056),(849,1056),(854,1061),(854,1179),(849,1184),(815,1184),(810,1179)]))
    f.append(P([(928,1075),(934,1075),(942,1068),(978,1068),(986,1075),(992,1075),(992,1101),(986,1101),(978,1108),(942,1108),(934,1101),(928,1101)]))
    w+=seg_gap((928,1075),(928,1101),5)+seg_gap((992,1075),(992,1101),5)
    # dip rooms
    f.append(P([(688,953),(688,944),(691,941),(717,941),(723,947),(723,960),(751,960),(755,956),(765,956),(772,963),(772,973),(768,977),(768,1005),(781,1005),(784,1008),(784,1040),(781,1043),(755,1043),(749,1037),(749,1024),(721,1024),(717,1028),(707,1028),(700,1021),(700,1011),(704,1007),(704,979),(691,979),(688,976)]))
    l+=[L([(707,941),(707,961)]),L([(697,958),(697,979)]),L([(775,1005),(775,1026)]),L([(765,1023),(765,1043)])]
    l+=[L([(723,973),(749,973)]),L([(723,1011),(749,1011)]),L([(717,979),(717,1005)]),L([(755,979),(755,1005)])]
    H(589,689,960)
    f.append(P([(848,1264),(845,1261),(819,1261),(813,1267),(813,1280),(785,1280),(781,1276),(771,1276),(764,1283),(764,1293),(768,1297),(768,1325),(755,1325),(749,1331),(749,1357),(752,1360),(784,1360),(787,1357),(787,1344),(815,1344),(819,1348),(829,1348),(836,1341),(836,1331),(832,1327),(832,1299),(845,1299),(848,1296)]))
    l+=[L([(829,1261),(829,1281)]),L([(839,1278),(839,1299)]),L([(749,1341),(769,1341)]),L([(766,1351),(787,1351)])]
    l+=[L([(787,1293),(813,1293)]),L([(787,1331),(813,1331)]),L([(781,1299),(781,1325)]),L([(819,1299),(819,1325)])]
    V(1359,1459,768)
    put(S,f,w,l)
    for y in(1088,1152):
        bridges.append(aff(box(892,y-14,900,y+14),S))
        for yy in(y-14,y+14):
            parts.extend(aff(q,S) for q in(L([(889,yy),(892,yy)]),L([(900,yy),(903,yy)])))
            hidden.append(aff(L([(892,yy),(900,yy)]),S))
        parts.extend(aff(L([(x,y-14),(x,y+14)]),S) for x in(892,900))
# --- the halls on the middle axis
f=[];w=[]
hall=lambda y0,y1:P([(1002,y0+5),(1007,y0),(1041,y0),(1046,y0+5),(1046,y1-5),(1041,y1),(1007,y1),(1002,y1-5)])
f+=[hall(864,992),hall(1184,1312)]
for y0 in(992,1120): f.append(P([(1011,y0),(1011,y0+6),(1004,y0+14),(1004,y0+50),(1011,y0+58),(1011,y0+64),(1037,y0+64),(1037,y0+58),(1044,y0+50),(1044,y0+14),(1037,y0+6),(1037,y0)]))
for y in(992,1056,1120,1184): w+=seg_gap((1011,y),(1037,y),5)
f.append(P([(992,1072),(1008,1056),(1040,1056),(1056,1072),(1056,1104),(1040,1120),(1008,1120),(992,1104)]))
f+=[box(1017,653,1031,743),box(1017,774,1031,826),box(1017,857,1031,865),box(1017,1311,1031,1319)]
half=[(1017,742),(1005,742),(998,749),(998,761),(992,761),(992,775),(1017,775)]
for k in(I,(1,0,0,-1,0,1600)): f.append(aff(P(half+[(2048-x,y) for x,y in half[::-1]]),k))
l=[L([(x,a),(x,b)]) for x in(1017,1031) for a,b in((742,764),(836,858))]
put(I,f,w,l)
pits.append(aff(P([(5,14)]+lobes[1:-1]+[(-5,14),(-5,6),(-7,3),(-7,-3),(-3,-7),(3,-7),(7,-3),(7,3),(5,6)]),at(1024,1088)))
# --- write it, area by area
areas=[("north-tower","North tower",box(860,470,1130,669)),("north-descent","Descent to the north tower",box(980,669,1068,864)),
("west-tower","West tower",box(400,850,605,1130)),("west-sunken-room","West sunken room",box(605,930,784,1050)),
("east-tower","East tower",box(1443,790,1650,1070)),("east-sunken-room","East sunken room",box(1264,930,1443,1050)),
("southwest-tower","Southwest tower",box(660,1443,930,1640)),("southwest-sunken-room","Southwest sunken room",box(740,1250,848,1443)),
("southeast-tower","Southeast tower",box(1170,1443,1440,1640)),("southeast-sunken-room","Southeast sunken room",box(1200,1250,1308,1443)),
("middle-halls","Halls of the middle",unary_union([box(1002,864,1046,1320),box(928,1050,1120,1125)]))]
used=unary_union([a[2] for a in areas])
areas+=[("west-halls","West halls",box(784,860,1024,1320).difference(used)),("east-halls","East halls",box(1024,860,1264,1320).difference(used))]
total=unary_union(floors); solid=total; total=total.difference(unary_union(pits))
led=unary_union(ledges)
wl=unary_union([solid.boundary]+parts).difference(L([(1016.9,1319),(1031.1,1319)]).buffer(.01)).difference(unary_union(hidden))
led=led.difference(wl)
def lines(g):
    if g.is_empty: return []
    g=[q for q in getattr(g,'geoms',[g]) if q.geom_type in('LineString','LinearRing') and q.length>.5]
    if not g: return []
    m=linemerge(g) if len(g)>1 else g[0]
    return list(getattr(m,'geoms',[m]))
odd=set()
def r(v):
    if abs(v-round(v))>.06: odd.add(round(v,2))
    return str(round(v))
def pts(c):
    o=[]
    for p in c:
        q=(round(p[0],2),round(p[1],2))
        if len(o)>1 and abs((o[-1][0]-o[-2][0])*(q[1]-o[-2][1])-(o[-1][1]-o[-2][1])*(q[0]-o[-2][0]))<.02 and ((o[-1][0]-o[-2][0])*(q[0]-o[-1][0])+(o[-1][1]-o[-2][1])*(q[1]-o[-1][1]))>=0: o.pop()
        if not o or q!=o[-1]: o.append(q)
    return o
def d(c,close=False):
    o=pts(c)
    if close and o[0]==o[-1]: o=o[:-1]
    return "M"+" L".join(r(x)+" "+r(y) for x,y in o)+(" Z" if close else "")
n={}
def el(kind,layer,cls,dd,extra=""):
    n[kind]=n.get(kind,0)+1
    return f'<path id="{kind}-{n[kind]}" data-layer="{layer}" class="{cls}"{extra} d="{dd}"/>'
def poly(g): return " ".join(d(c.coords,True) for c in [g.exterior,*g.interiors])
out=[]
for aid,name,b in areas:
    e=[]
    for g in getattr(total.intersection(b),'geoms',[total.intersection(b)]):
        if g.geom_type=='Polygon' and g.area>1: e.append(el("floor","floor-L0","rm-f-floor_built",poly(g),' fill-rule="evenodd"'))
    for g in bridges:
        if b.contains(g.centroid): e.append(el("floor","floor-L1","rm-f-floor_built",poly(g)))
    def wh(src): return [q for q in lines(src.intersection(b))]
    for q in wh(wl): e.append(el("wall","walls","rm-s-wall_built",d(q.coords,q.is_ring)))
    for q in wh(led): e.append(el("ledge","walls","rm-s-wall_built",d(q.coords)))
    for q in pits:
        if b.contains(q.centroid): e.append(el("wall","walls","rm-s-wall_built",poly(q),' data-pit="1"'))
    for q in hidden:
        if b.contains(q.centroid): e.append(el("wall","walls-hidden","rm-s-wall_built",d(q.coords)))
    out.append(f'<g id="{aid}" data-name="{name}">\n'+"\n".join(e)+"\n</g>")
out.append('<g id="south-exit" data-name="South exit">\n'+el("floor","context","rm-f-floor_built","M1017 1319 L1031 1319 L1031 1375 L1017 1375 Z",' data-covered="no"')+"\n</g>")
s=open('scratch/r0.svg').read(); s=s[:s.index('</defs>')+7]+'\n</svg>'
open('out/drawing.svg','w').write(s.replace('</svg>',"\n".join(out)+"\n</svg>"))
print('off whole px',odd)
# --- compare with the walkable floor
import json; from shapely.geometry import shape
g=json.load(open('walkable.geojson'))
w=max((shape(q['geometry']) for q in g['features']),key=lambda q:q.area)
print(n,"area drawn",round(total.area),"walkable",round(w.area))
for nm,z in(("walkable, not drawn",w.difference(total)),("drawn, not walkable",total.difference(w))):
    z=z.buffer(-1.6).buffer(1.6)
    print(nm,[([round(v) for v in q.bounds],round(q.area)) for q in sorted(getattr(z,'geoms',[z]),key=lambda q:-q.area) if q.area>12][:40])

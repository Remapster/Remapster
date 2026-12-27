"""Writes out/drawing.svg for 56/7. Outline from the walkable floor, simplified; west cave, pools, ledges by hand."""
import re,sys
sys.path.insert(0,'scratch')
from base import S,clean
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union
ext,ints=clean(S,1.5,1.8)
_,small=clean(S,0.4,0.9)
rings=[r for r in ints if Polygon(r).area>400]
small=[r for r in small if Polygon(r).area<=400]
def ring(r): return r[:-1] if r[0]==r[-1] else r
ext=ring(ext); rings=[ring(r) for r in rings]; small=[ring(r) for r in small]
allr=[ext]+rings
def onwall(p):
    """the point on the nearest wall ring, made a vertex of it"""
    best=None
    for r in allr:
        n=len(r)
        for i in range(n):
            s=LineString([r[i],r[(i+1)%n]]); d=s.distance(Point(p))
            if best is None or d<best[0]: best=(d,r,i,s)
    d,r,i,s=best
    q=s.interpolate(s.project(Point(p))); q=(round(q.x),round(q.y))
    for v in (r[i],r[(i+1)%len(r)]):
        if Point(v).distance(Point(q))<=2.5: return v
    r.insert(i+1,q); print('wall point',p,'->',q,'off',round(d,1)); return q
def put(p,near):
    """force a vertex p in the segment nearest to p (a gate's narrow place), dropping vertices closer than near"""
    q=onwall(p)
    for r in allr:
        if q in r:
            i=r.index(q); r[i]=p
            for k in [v for v in r if v!=p and Point(v).distance(Point(p))<near]: r.remove(k)
            return
put((754,1239),2); put((754,1257),2); put((1144,924),4); put((1144,932),4)
# straight mouths at the passages: both corners are vertices of the wall
M={'west-n':((760,1101),(760,1129)),'west-s':((760,1174),(760,1203)),'56-5':((952,922),(952,934)),
 '56-10n':((1272,1050),(1272,1062)),'56-10s':((1272,1242),(1272,1254)),'56-8':((1362,960),(1374,960)),
 '56-9w':((722,1344),(734,1344)),'56-9e':((914,1344),(926,1344))}
C={'west-n':[(742,1099),(722,1103),(722,1151),(735,1150),(741,1145),(747,1138),(754,1138)],'west-s':[(745,1173),(742,1183),(736,1184),(728,1178),(722,1180),(722,1208),(736,1203),(750,1200)],'56-5':[(918,922),(918,934)],
 '56-10n':[(1306,1050),(1306,1062)],'56-10s':[(1306,1242),(1306,1254)],'56-8':[(1362,994),(1374,994)],
 '56-9w':[(722,1378),(734,1378)],'56-9e':[(914,1378),(926,1378)]}
# banks: a = water polygon, l = the lines of its bank
north=[(760,1129),(766,1132),(777,1145),(785,1149),(808,1149),(815,1144),(820,1133),(826,1130),(832,1134),(835,1142),(844,1147),(846,1151),(841,1158),(839,1165),(831,1169)]
south=[(760,1174),(771,1170),(776,1162),(784,1162),(790,1168),(796,1167),(797,1159),(801,1156)]
sb=onwall((808,1158)); south.append(sb)
e0=onwall((875,1157)); e1=onwall((875,1210))
s0=onwall((780,1226)); s1=onwall((773,1276))
eastN=[e0,(863,1154),(857,1156),(853,1161),(852,1173),(841,1176),(833,1178),(829,1177),(821,1175),(817,1177),(815,1187),(820,1195)]
eastS=[(829,1195),(833,1190),(839,1192),(846,1198),(849,1204),(859,1205),(867,1211),e1]
swN=[s0,(790,1227),(800,1229),(804,1236),(809,1241),(816,1242),(820,1236)]
swS=[(829,1236),(833,1243),(832,1255),(827,1257),(820,1256),(808,1256),(797,1259),(794,1273),(786,1278),s1]
north.append((829,1177))
c0=onwall((806,1190)); chan=[c0,(811,1190),(815,1187)]
poolW=[(820,1210),(814,1211),(805,1209),(801,1214),(803,1219),(809,1220),(817,1217),(820,1215)]
poolE=[(829,1217),(836,1216),(840,1213),(845,1214),(845,1219),(837,1223),(835,1229),(829,1230)]
hidW=[(820,1210),(820,1198),(827,1195),(826,1208),(820,1215)]
hidE=[(829,1217),(824,1223),(821,1235),(826,1238),(829,1230)]
P1=[(840,1257),(848,1256),(854,1262),(854,1268),(850,1272),(845,1273),(841,1271),(837,1266),(837,1260)]
poolS=[(827,1257),(831,1262),(837,1266)]; poolS2=[(845,1273),(846,1282),(840,1289),(834,1291),(830,1299),(826,1302),(821,1302),(815,1297),(813,1290),(805,1286),(802,1281),(807,1274),(808,1268),(817,1264),(820,1256)]
P2=[(1131,1162),(1138,1161),(1143,1166),(1148,1171),(1147,1176),(1140,1179),(1134,1178),(1130,1173),(1129,1167)]
poolX=[(1148,1171),(1152,1167),(1154,1160),(1163,1158),(1166,1154),(1162,1146),(1153,1142),(1150,1133),(1146,1131),(1141,1131),(1137,1135),(1135,1143),(1125,1147),(1122,1152),(1125,1157),(1131,1162)]
def along(a,b):
    """the shorter way from a to b on the outer wall"""
    i,j=ext.index(a),ext.index(b); n=len(ext)
    f=[ext[(i+k)%n] for k in range((j-i)%n+1)]; g=[ext[(i-k)%n] for k in range((i-j)%n+1)]
    return min(f,g,key=lambda q:LineString(q).length)
for m in M.values():
    for p in m:
        if p not in ext:
            q=onwall(p); i=ext.index(q)
            if Point(q).distance(Point(p))<=3: ext[i]=p
            else: ext.insert(i+1,p)
assert Polygon(ext).is_valid
ravine=Polygon(north+eastN[8:11]+[c0 and chan[1]]+along(c0,sb)+south[::-1][1:])
floor=Polygon(ext,rings+small)
print('ravine',ravine.is_valid,round(ravine.area),'floor',floor.is_valid)
waters=[ravine,Polygon(poolW+hidW[::-1][1:-1]),Polygon(poolE+hidE[::-1][1:-1]),
 Polygon(poolS+P1[6:7]+poolS2),Polygon(poolX+[(1138,1161),(1143,1166)]),Polygon(P1),Polygon(P2)]
for w in waters: print(w.is_valid,round(w.area),end=' ')
wet=unary_union([w.buffer(0) for w in waters]); F=floor.difference(wet)
parts=[p for p in getattr(F,'geoms',[F])]; print('\nfloor parts',[round(p.area) for p in parts])
parts=[p for p in parts if p.area>60]
P=lambda c:' '.join('%d,%d'%(round(x),round(y)) for x,y in c)
def dpath(p):
    o=''
    for r in [p.exterior]+list(p.interiors):
        if Polygon(r).area<4: continue
        c=[]
        for x,y in r.coords[:-1]:
            q=(round(x),round(y))
            if not c or c[-1]!=q: c.append(q)
        o+='M'+' L'.join('%d,%d'%q for q in c)+' Z '
    return o.strip()
G={}; N={'floor':0,'wall':0,'ledge':0}
def add(area,kind,layer,cls,tag):
    N[kind]+=1; G.setdefault(area,[]).append('<%s id="%s-%d" class="%s" data-layer="%s"/>'%(tag,kind,N[kind],cls,layer))
fl=lambda a,l,c,pts: add(a,'floor',l,c,'polygon points="%s"'%P(pts))
ln=lambda a,k,pts,c='rm-s-wall',l='walls': add(a,k,l,c,'polyline points="%s"'%P(pts))
rg=lambda a,k,pts,c='rm-s-wall': add(a,k,'walls',c,'polygon points="%s"'%P(pts))
for p in parts: add('tunnels','floor','floor-L0','rm-f-floor_field','path d="%s"'%dpath(p))
for k,m in M.items(): fl('passages','context','rm-f-floor_field',[m[0]]+C[k]+[m[1]])
# outer wall, open at the passages; the strip of the west cut between the banks is water
cuts=[]
n=len(ext)
openings={frozenset(m) for m in M.values()}|{frozenset(((760,1129),(760,1174)))}
isopen=lambda i: any(LineString(list(o)).buffer(0.6).contains(LineString([ext[i],ext[(i+1)%n]])) for o in openings)
st=next(i for i in range(n) if isopen(i))
run=[]
for k in range(1,n+1):
    i=(st+k)%n
    run.append(ext[i])
    if isopen(i):
        if len(run)>1: ln('tunnels','wall',run)
        run=[]
if len(run)>1: ln('tunnels','wall',run)
for r in rings: rg('tunnels','wall',r)
for r in small: rg('tunnels','wall',r)
for l in (north,south,chan): ln('west-cave','ledge',l)
for l in (eastN,eastS,swN,swS): ln('west-cave','ledge',l)
for l in (poolW,poolE,poolS,poolS2): ln('west-cave','ledge',l)
rg('west-cave','wall',P1)
fl('west-cave','floor-L1','rm-f-floor_built',[(820,1195),(829,1195),(829,1236),(820,1236)])
ln('west-cave','wall',[(820,1195),(820,1236)],'rm-s-wall_built'); ln('west-cave','wall',[(829,1195),(829,1236)],'rm-s-wall_built')
rg('east-cave','wall',P2); ln('east-cave','ledge',poolX)
for l in ([(1043,1182),(1050,1180),(1062,1178),(1073,1179)],[(1108,1053),(1106,1060),(1105,1070),(1107,1080)],
          [(1245,1118),(1238,1113),(1228,1114),(1217,1114)],[(925,1246),(918,1241),(908,1242),(897,1242)],[(1178,1250),(1180,1240),(1181,1232),(1181,1224)]):
    ln('ramp-chambers','ledge',l[:-1]+[onwall(l[-1])])
# the lofts of the store cave: planks, to the rock behind them
stc=min(rings,key=lambda r:Polygon(r).distance(Point(1140,900)) if any(v[0]<1095 and 900<v[1]<912 for v in r) else 1e9)
def loft(corner,close,name):
    a=onwall(corner[0]); b=onwall(corner[-1]); r=stc; i,j=r.index(a),r.index(b); n=len(r)
    f=[r[(j+k)%n] for k in range((i-j)%n+1)]; g=[r[(j-k)%n] for k in range((j-i)%n+1)]
    back=min(f,g,key=lambda q:LineString(q).length)
    c=[a]+corner[1:-1]+[b]; fl('store-cave','floor-L1','rm-f-floor_built',c+back[1:-1]); return c
c=loft([(1088,918),(1112,918),(1112,909),(1120,909),(1120,903)],0,'n'); ln('store-cave','ledge',c,'rm-s-wall_built')
c=loft([(1088,938),(1112,938),(1112,948),(1120,948),(1120,954)],0,'s'); ln('store-cave','ledge',c[:2]+[(1112,945)],'rm-s-wall_built'); ln('store-cave','ledge',[(1120,940),c[-1]],'rm-s-wall_built')
ln('tunnels','wall',[(754,1239),(754,1243)],'rm-s-wall_built'); ln('tunnels','wall',[(754,1257),(754,1253)],'rm-s-wall_built')
names=[('tunnels','Tunnels'),('passages','Passages'),('west-cave','West cave'),('east-cave','East cave'),('ramp-chambers','Ramp chambers'),('store-cave','Store cave')]
head=open('drawing.svg').read().rsplit('</svg>',1)[0]
open('out/drawing.svg','w').write(head+''.join('<g id="%s" data-name="%s">\n%s\n</g>\n'%(i,t,'\n'.join(G[i])) for i,t in names)+'</svg>\n')
print(N,'ext points',len(ext))

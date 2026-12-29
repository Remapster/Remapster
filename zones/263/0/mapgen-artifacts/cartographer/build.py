import json,math
from shapely.geometry import shape,Polygon,LineString,box,Point
from shapely.ops import unary_union
d=json.load(open('walkable.geojson'))
U=unary_union([shape(f['geometry']).buffer(0) for f in d['features']])
pg=Polygon
FILL=[
 # west arena: ring of roots, drawn to the bank behind them
 pg([(593,1132),(597,1122),(608,1118),(622,1117),(635,1117),(650,1121),(655,1133),(655,1155),(655,1165),(660,1172),(668,1176),(680,1176),(680,1185),(663,1184),(650,1181),(641,1178),(625,1178),(610,1178),(598,1176),(593,1164)]),
 pg([(685,1157),(691,1157),(691,1171),(685,1171)]),
 # hollow ends
 pg([(990,850),(999,850),(1001,853),(1005,854.5),(1010.5,854.5),(1013,860),(1010.5,866),(1005,868),(997,864.5),(995.5,867),(997,870),(990,870)]),
 pg([(1318,870),(1321,868),(1323,862),(1322,857),(1328,855),(1334,857),(1336,863),(1333,868),(1333,871),(1335,873),(1338,872),(1338,878),(1318,878)]),
 pg([(1022,1330),(1031,1330),(1032,1333),(1037,1335),(1042.5,1334),(1045,1340),(1042.5,1346),(1037,1348),(1029,1344.5),(1027,1347),(1029,1350),(1022,1350)]),
 # floor at the pond, up to its shore
 pg([(884,780),(884,783),(880,785),(877,787),(883,789),(888,793),(886,797),(892,795),(897,790),(900,785)]),
 # behind claws of roots and a thin root fence: floor goes on
 box(1014,785,1019,797),box(1300,1259,1306,1268),box(1300,1321,1306,1328),
 pg([(1202,1305),(1210,1305),(1210,1319),(1202,1319)]),
]
MW=((716,922),(723,922)); ME=((1230,1024),(1237,1024)); MSW=((749,1120),(756,1118)); MSE=((813,1112),(813,1121))
SHORE=[(877,787),(883,789),(888,793),(886,798)]
CUT=[box(680,860,723.5,922),box(1190,1024,1242,1062),pg([(740,1121),(749,1120),(756,1118),(775,1118),(775,1160),(740,1160)]),box(775,1100,813,1160),
 pg([(870,785),*SHORE,(884,802),(884,812),(866,812),(866,785)])]
# floor, closed over notches and opened of spurs, its edge moved 1 px out onto the bank
V=unary_union([U,*FILL]).buffer(2.8).buffer(-2.8-1.8).buffer(1.8+1.0)
V=V.difference(unary_union(CUT))
PS=[p for p in getattr(V,'geoms',[V]) if p.area>500]
MARK=[(list(m),True) for m in (MW,ME,MSW,MSE)]+[(SHORE,True)]
from shapely.ops import substring
def thin(P,closed):
    P=[(round(x),round(y)) for x,y in P]
    if closed and P[0]==P[-1]: P=P[:-1]
    i=0
    while True:
        n=len(P); hit=None
        for i in range(n if closed else n-2):
            j=(i+1)%n
            if math.dist(P[i],P[j])<3.2 and n>5: hit=j if closed or j<n-1 else i; break
        if hit is None: break
        P.pop(hit)
    if not closed and len(P)>2 and math.dist(P[0],P[1])<3.2: P.pop(1)
    if not closed and len(P)>2 and math.dist(P[-1],P[-2])<3.2: P.pop(-2)
    return P
def ring(r):
    """[(points, open)] round the ring; a mark replaces the part it spans"""
    L=LineString(r.coords); T=L.length; sp=[]
    for m,o in MARK:
        A,B=Point(m[0]),Point(m[-1])
        if L.distance(A)<4 and L.distance(B)<4:
            a,b=L.project(A),L.project(B)
            if (b-a)%T<=T/2: sp.append((a,(b-a)%T,m))
            else: sp.append((b,(a-b)%T,m[::-1]))
    if not sp:
        P=thin(Polygon(r).simplify(1.1).exterior.coords,True); return [(P+P[:1],False)]
    sp.sort(); out=[]
    LL=LineString(list(L.coords)+list(L.coords)[1:])
    for k,(a,w,m) in enumerate(sp):
        out.append((list(m),True)); e=a+w
        nx=sp[(k+1)%len(sp)]; na=nx[0]
        while na<=e: na+=T
        if e>=T: e-=T; na-=T
        seg=[c for c in substring(LL,e,na).coords]
        seg=[m[-1],*[c for c in seg[1:-1] if math.dist(c,m[-1])>2 and math.dist(c,nx[2][0])>2],nx[2][0]]
        out.append((thin(LineString(seg).simplify(1.1).coords,False),False))
    return out
RR=[[ring(p.exterior),*[ring(h) for h in p.interiors if Polygon(h).area>14]] for p in PS]
def pts(R):
    q=[]
    for P,_ in R: q+=P[:-1]
    return q
rings=[[pts(R) for R in R0] for R0 in RR]
for r in rings: print('valid',Polygon(r[0],r[1:]).is_valid,'pts',len(r[0]),sum(map(len,r[1:])),'holes',len(r)-1)
print('marks used',sum(o for R0 in RR for R in R0 for _,o in R))
def region(a,b):
    x,y=(a[0]+b[0])/2,(a[1]+b[1])/2
    if x<762 and y>1080: return 'west'
    if y<960 or (y<1105 and x>1160): 
        return 'north-west' if x<900 and y>870 else 'north' if x<1160 else 'north-east'
    if y<1195 and x<1160: return 'middle'
    return 'south-west' if x<1100 and y>1215 else 'south-east' if x>1130 or y>1215 else 'middle'
runs=[]
def turn(P,i):
    a,b,c=P[i-1],P[i],P[i+1]
    return abs((math.degrees(math.atan2(c[1]-b[1],c[0]-b[0])-math.atan2(b[1]-a[1],b[0]-a[0]))+180)%360-180)
for R0 in RR:
  for R in R0:
    for P,o in R:
        if o: continue
        g=[region(a,b) for a,b in zip(P,P[1:])]
        cuts=[]
        for i in range(1,len(g)):
            if g[i]!=g[i-1]:
                j=min(range(max(1,i-7),min(len(P)-1,i+8)),key=lambda k:turn(P,k))
                if j-(cuts[-1] if cuts else 0)>12 and len(P)-j>12: cuts.append(j)
        for x,y in zip([0,*cuts],[*cuts,len(P)-1]):
            G_=max(set(g[x:y]),key=g[x:y].count); runs.append((G_,P[x:y+1]))
NAMES={'weald':'Floor of the weald','west':'West arena and its path','north-west':'North-west paths','north':'North paths','north-east':'North-east paths','middle':'Middle paths','south-west':'South-west paths','south-east':'South-east paths','covered-way':'Covered way in the west','exit-woh-gates':'Way to Woh Gates','exit-cirdas-caverns':'Way to Cirdas Caverns'}
G={k:[] for k in NAMES}
pd=lambda l,z='':'M'+' L'.join(f'{x},{y}' for x,y in l)+z
nf=nw=0
def floor(g,dd,cls,layer='floor-L0',extra=''):
    global nf; nf+=1; G[g].append(f'<path id="floor-{nf}" class="{cls}" data-layer="{layer}"{extra} fill-rule="evenodd" d="{dd}"/>'.replace(' fill-rule="evenodd"',' fill-rule="evenodd"' if dd.count('M')>1 else ''))
def wall(g,l,cls='rm-s-wall'):
    global nw; nw+=1; z=''
    if l[0]==l[-1]: l=l[:-1]; z=' Z'
    G[g].append(f'<path id="wall-{nw}" class="{cls}" data-layer="walls" d="{pd(l,z)}"/>')
for R0 in rings: floor('weald',' '.join(pd(r,' Z') for r in R0),'rm-f-floor_field')
for g,l in runs: wall(g,l)
wall('north',SHORE,'rm-s-water_edge')
wall('north',[SHORE[0],(874,790),(874,796),(877,804),(882,801),SHORE[-1]])
def covered(g,A,B):
    floor(g,pd(A+B[::-1],' Z'),'rm-f-paper'); wall(g,A,'rm-s-trail'); wall(g,B,'rm-s-trail')
A=[MW[0],(714,917),(716,910),(716,903),(713,898),(707,896),(700,895)]
B=[MW[1],(722,916),(724,910),(725,903),(722,897),(717,892),(709,889),(700,888)]
covered('exit-woh-gates',A,B)
floor('exit-woh-gates',pd([(700,895),(693,893),(688,888),(684,881),(684,866),(692,866),(692,876),(690,881),(695,886),(700,888)],' Z'),'rm-f-paper','context',' data-covered="yes"')
A=[ME[1],(1240,1026),(1237,1032),(1237,1040),(1234,1047),(1229,1053),(1221,1056),(1212,1056)]
B=[ME[0],(1229,1032),(1229,1040),(1225,1046),(1219,1049),(1212,1049)]
covered('exit-cirdas-caverns',A,B)
floor('exit-cirdas-caverns',pd([(1212,1056),(1203,1053),(1198,1047),(1195,1040),(1195,1026),(1204,1026),(1204,1036),(1202,1041),(1206,1045),(1212,1049)],' Z'),'rm-f-paper','context',' data-covered="yes"')
A=[MSW[0],(749,1128),(748,1137),(754,1147),(760,1150),(774,1153),(784,1144),(788,1134),(787,1125),(792,1119),(804,1119),(810,1122),MSE[1]]
B=[MSW[1],(757,1127),(756,1134),(758,1140),(762,1143),(769,1144),(774,1145),(780,1139),(780,1130),(785,1118),(794,1111),(804,1113),MSE[0]]
covered('covered-way',A,B)
s=open('out/drawing.svg').read(); head=s[:s.index('</defs>')+7]
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(f'<g id="{k}" data-name="{NAMES[k]}">\n'+'\n'.join(v)+'\n</g>' for k,v in G.items() if v)+'\n</svg>\n')
print({k:len(v) for k,v in G.items()})

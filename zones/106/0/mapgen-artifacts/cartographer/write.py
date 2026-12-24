import sys;sys.path.insert(0,'scratch')
from build import *
import re
L1s=unary_union([P[k].buffer(3).buffer(-3) for k in(6,8,9,10,11,12,13,14)])
W=unary_union([WS,WN])
L1p={k:big(set_precision(big((P[k].buffer(2).buffer(-2)&W).buffer(-1).buffer(1.05)).simplify(1),1.0)) for k in(6,8,9,10,11,12,13,14)}
L1u=unary_union(list(L1p.values()))
# gorge
mb=smooth(mainbank.difference(B(560,995,590,1025)&mainbank.buffer(-99)),1.2)
ALL=unary_union([p for p in polys(mb)])
deck=Polygon([(567,1000),(573,1000),(577,1018),(571,1018)])
N=[];
cl=ALL.union(deck).buffer(22).buffer(-22)
water=[p for p in polys(cl.difference(ALL.union(deck)).buffer(-2).buffer(2)) if p.area>400]
print('water',[(round(p.area),[round(x) for x in p.bounds]) for p in water])
wt=unary_union(water+[Polygon([(806,933),(813,932),(824,939),(824,950),(813,957),(806,955)]),Polygon([(452,1031),(443,1031),(438,1027),(412,1041),(412,1045),(436,1053),(443,1049),(452,1048)])]).buffer(.5).buffer(-.5)
EF=Polygon([(806,918),(832,918),(832,990),(806,990)]).difference(B(816,937,840,952))
bank=ALL.union(deck).union(ALL.buffer(9).difference(wt.buffer(.6)))
bank=bank.difference(B(400,980,438,1100)).difference(B(818,880,900,1000)).union(EF.difference(wt)).difference(E)
bank=bank.difference(W).union((ALL&L1u))
bank=big(simp(big(bank.buffer(.6).buffer(-.6)),1.2))
shore=simp(wt,1.4)
OUT={};CNT={'wall':0,'floor':0,'slope':0}
def nid(k): CNT[k]+=1; return f'{k}-{CNT[k]}'
def ring(c): return 'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in list(c)[:-1])+' Z'
def add(a,s): OUT.setdefault(a,[]).append(s)
def floor(a,g,layer='floor-L0',cls='rm-f-floor_field'):
  for p in polys(g):
    if p.area<4: continue
    add(a,f'<path id="{nid("floor")}" class="{cls}" data-layer="{layer}" d="{" ".join(ring(r.coords) for r in [p.exterior,*p.interiors])}"/>')
def wall(a,c,cls='rm-s-wall',layer='walls',id=None):
  q=[];
  for x,y in c:
    r=(round(x),round(y))
    if not q or q[-1]!=r: q.append(r)
  if len(q)<2: return
  z=len(q)>3 and q[0]==q[-1]
  add(a,f'<path id="{id or nid("wall")}" class="{cls}" data-layer="{layer}" d="M{" L".join("%d,%d"%p for p in (q[:-1] if z else q))}{" Z" if z else ""}"/>')
# context
def ctx(g): return simp(smooth(big(g),1.0),1)
C={}
C['kon']=ctx(P[2]&B(560,804,640,838)); C['sgw']=ctx(P[1]&B(605,1533,700,1569)); C['sge']=ctx(P[0]&B(955,1375,1040,1413))
e0=unary_union([P[0]])
def tn(b,q):
  dx,dy=(0,5) if b.bounds[1]>1000 else (7,0)
  b=B(b.bounds[0]-dx,b.bounds[1]-dy,b.bounds[2],b.bounds[3])
  return ctx((e0&b).buffer(1).union(Polygon(q)).buffer(1.5).buffer(-1.5)&B(b.bounds[0],b.bounds[1],b.bounds[2]+20,b.bounds[3]+20)).difference(E)
C['palb']=tn(CUT['palb'],[(1402,364),(1418,362),(1418,369),(1402,371)])
C['old1']=tn(CUT['old1'],[(1366,717),(1384,714),(1384,721),(1366,723)])
C['old2']=tn(CUT['old2'],[(1462,748),(1480,746),(1480,752),(1462,755)])
C['bast']=tn(CUT['bast'],[(1509,1084),(1505,1097),(1513,1099),(1518,1086)])
TS=Polygon([(442,1049),(442,1059),(438,1062),(436,1066),(430,1066),(432,1060),(436,1053)])
TSc=Polygon([(430,1066),(436,1066),(435,1082),(434,1098),(427,1098),(429,1080)])
TN=Polygon([(443,1021),(443,1030),(436,1024),(432,1017),(430,1007),(436,1007),(438,1015)])
opn=unary_union([g.buffer(1.6) for g in C.values()])
C={k:big(set_precision(big(g.buffer(-1.6).buffer(1.6,join_style=2)),1.0)) for k,g in C.items()}
def ends(g,y): return sorted({(x,yy) for x,yy in g.exterior.coords if abs(yy-y)<=2})
print('ends',ends(WS,1533),ends(E,1375),ends(WN,838),[p for p in E.exterior.coords if 1494<p[0]<1532 and 1055<p[1]<1070], list(C['kon'].exterior.coords), list(C['bast'].exterior.coords))
C['kon']=Polygon([(571,838),(583,838),(585,824),(590,814),(596,804),(572,804),(572,816),(569,829)])
C['bast']=Polygon([(1517,1065),(1524,1064),(1523,1078),(1516,1098),(1507,1095),(1514,1080)])
C['palb']=Polygon([(1379,374),(1391,369),(1402,366),(1416,363),(1418,369),(1405,371),(1396,374),(1383,382)]).difference(E)
C['old1']=Polygon([(1347,726),(1359,720),(1382,714),(1384,720),(1366,726),(1352,733)]).difference(E)
C['old2']=Polygon([(1443,760),(1452,753),(1478,746),(1480,752),(1459,759),(1447,764)]).difference(E)
for _k in('palb','old1','old2'): C[_k]=big(set_precision(big(C[_k]),1.0))
a,b=ends(WS,1533)[0],ends(WS,1533)[-1]; C['sgw']=Polygon([a,b,(b[0],1548),(646,1569),(624,1569),(629,1552)])
a,b=ends(E,1375)[0],ends(E,1375)[-1]; C['sge']=Polygon([a,b,(b[0]-1,1390),(999,1411),(975,1411),(981,1392)])
for k,g in C.items():
  print(k,[round(x) for x in g.bounds],round(g.area)); 
# floors
floor('gorge',bank)
floor('west-lowland',set_precision(WS.difference(L1u),1.0)); floor('west-lowland',set_precision(WN.difference(L1u),1.0))
for k,g in L1p.items(): floor('west-lowland',g,'floor-L1')
timber=Polygon([(716,962),(724,962),(727,988),(719,988)])
floor('gorge',timber,'floor-L1','rm-f-floor_built')
Ef=set_precision(E.difference(CR),1.0); floor('east-highland',big(Ef))
for g in C.values(): floor('exits',g,'context')
floor('gorge',TS,'floor-L1','rm-f-paper'); floor('gorge',TN,'floor-L1','rm-f-paper'); floor('exits',TSc,'context')
# walls
def bw(a,g,minus):
  for r in [g.exterior,*g.interiors]:
    if r.length<62 and Polygon(r).bounds[0]<530 and Polygon(r).bounds[1]>1250 and Polygon(r).bounds[3]<1290:
      wall(a,Polygon(r).minimum_rotated_rectangle.exterior.coords,'rm-s-wall_built'); continue
    for l in lines(LineString(r.coords).difference(minus)):
      if l.length>5: wall(a,l.coords)
_c=[p for p in C['bast'].exterior.coords if p[1]<=1066]
BASTL=[(1499,1063),(min(_c)[0],min(_c)[1])];BASTR=[(1528,1063),(max(_c)[0],max(_c)[1])]
print(BASTL,BASTR)
mouth=B(818,939,830,950)
bw('east-highland',E,unary_union([opn,mouth]))
eb=E.boundary.buffer(1.4)
bridgeN=B(717,955,724,970); bridgeS=B(720,978,728,992)
timN=timber.buffer(-.4)
bw('west-lowland',WS,unary_union([opn,eb,timN])); bw('west-lowland',WN,unary_union([opn,eb,timN]))
for a,b in (((716,962),(719,988)),((724,962),(727,988))): wall('gorge',(a,b),'rm-s-wall_built')
for a,b in (((567,1001),(571,1018)),((573,1001),(577,1018))): wall('gorge',(a,b),'rm-s-wall_built')
dk=deck.buffer(1.5)
seg=unary_union([shore.boundary]).intersection(bank.buffer(2.2)).difference(B(400,1000,438,1060)).difference(B(823,930,835,960)).difference(E.buffer(.5)).difference(dk).difference(timber)
hid=unary_union([shore.boundary]).intersection(timber.buffer(.1))
for l in lines(seg):
  if l.length>6: wall('gorge',l.coords,'rm-s-water_edge')
for l in lines(hid): 
  if l.length>3: wall('gorge',l.coords,'rm-s-water_edge','walls-hidden')
back=unary_union([simp(mb,1.4).boundary]).intersection(L1u.buffer(2.5)).difference(wt.buffer(4)).difference(W.boundary.buffer(3)).intersection(W)
for l in lines(back):
  if l.length>14: wall('gorge',simp(l,1.2).coords if not simp(l,1.2).is_empty else l.coords,'rm-s-wall','walls-hidden')
wall('gorge',[(438,1024),(428,1033),(412,1040)]); wall('gorge',[(437,1056),(428,1049),(412,1046)])
# covered ways
tr=lambda c:wall('gorge',c,'rm-s-trail')
tr([(442,1049),(436,1053),(432,1060),(430,1066)]); tr([(442,1059),(438,1062),(436,1066)])
tr([(443,1021),(438,1015),(436,1007),(430,1007),(432,1017),(436,1024),(443,1030)])
tr([(822,938),(829,942),(837,942),(842,936),(845,926),(848,917),(838,914),(829,912)])
tr([(822,945),(834,948),(842,944),(849,936),(854,925),(860,916),(846,908),(831,901)])
tr([(829,912),(827,907),(831,901)])
# creeks
def cut_ring(p,i,j): return p
def sh(a,p,ends):
  c=list(p.exterior.coords); 
  l=LineString(c).difference(unary_union([LineString(e).buffer(.3) for e in ends]))
  for q in lines(l.intersection(E.buffer(-.8)) if p is ob3 else l): wall(a,q.coords,'rm-s-water_edge')
sh('east-highland',creekW,[[(819,951),(819,939)],[(974,903),(973,914)]])
sh('east-highland',creekE,[[(980,903),(980,913)]])
sh('east-highland',ob1,[[(1225,1041),(1238,1040)],[(1222,1101),(1237,1101)]])
sh('east-highland',ob2,[[(1223,1107),(1238,1107)],[(1254,1165),(1269,1165)]])
sh('east-highland',ob3,[[(1255,1171),(1271,1171)]])
for a,b in (((974,903),(973,914)),((980,903),(980,913)),((1222,1101),(1237,1101)),((1223,1107),(1238,1107)),((1254,1165),(1269,1165)),((1255,1171),(1271,1171))): wall('east-highland',(a,b),'rm-s-wall_built')
wall('east-highland',BASTL); wall('east-highland',BASTR)
# ledges
def led(i,pre=(),post=(),drop=(0,0)):
  t=T['wall-'+i][1]; t=t[drop[0]:len(t)-drop[1] or None]
  l=LineString(list(pre)+t+list(post)).simplify(1.5)
  wall('zegham-hill' if t[0][0]>1020 else 'east-highland',l.coords,id='ledge-'+i)
led('tf3413',[(1331,882)]); led('t8fc2b',[(1177,750)]); led('tca1ba',[(1070,893)],[(1137,797)]); led('t4fee2',[(1137,797)],(),(3,0))
led('tba24c',(),()) ; led('t45501',[(1083,973)]); led('tf7b77'); led('t0f342',[(1252,1037)]); led('t839f2'); led('t6a917',[(1342,978)],[(1331,910)])
led('t2c20d',(),[(1303,881)]); led('tdcd47',(),[(1138,862)]); led('t46c35',(),[(1299,933)]); led('t4681e',(),[(1299,920),(1304,908)])
led('t25933',(),[(1193,875)]); led('tef3e5',[(1203,853)]); led('t60665'); led('tda487',(),[(1222,845)]); led('tbb4c1',[(1309,880)],(),(4,0)); led('t4bac3')
led('t9d25c',(),(),(0,0)); led('t2a784',[(924,1134)])
names={'west-lowland':'West lowland','gorge':'Zeikt Creek gorge','east-highland':'East highland','zegham-hill':'Zegham Hill','exits':'Ways past the exits'}
s=open('drawing.svg').read().replace('</svg>','')
order=['gorge','west-lowland','east-highland','zegham-hill','exits']
# gorge: floor first, L1 pieces and lines after the land by layer; groups stay whole
for a in order:
  s+=f'<g id="{a}" data-name="{names[a]}">\n'+'\n'.join(OUT[a])+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n')
print(CNT,len(s))

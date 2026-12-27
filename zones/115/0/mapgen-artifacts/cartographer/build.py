import sys,re; sys.path.insert(0,'scratch')
from base import *
from shapely.ops import linemerge,substring
from shapely import set_precision
from shapely.affinity import scale
W=walk(); T=traced()
def close(g,r): return g.buffer(r).buffer(-r)
gorge=[box(1340,460,1445,560),box(1400,900,1540,1010),box(690,930,800,1060)]
F=close(W,3)
for b in gorge: F=F.union(close(W.intersection(b),6))
F=F.union(Polygon([(1440,950),(1452,958),(1462,975),(1476,986),(1474,996),(1462,988),(1448,975),(1436,962)]))
F=F.union(LineString([(1380,518),(1397,527)]).buffer(5)).union(LineString([(749,968),(746,988)]).buffer(5))
F=F.buffer(-2).buffer(2)
F=F.difference(box(780,520,793,534)).difference(box(1262,1081,1298,1130)).difference(box(1144,1296,1195,1328)).difference(box(815,1190,856,1212))
F=F.union(Point(1216,1024).buffer(20)).union(box(700,1340,800,1412).intersection(box(735,1375,768,1406))).union(box(1104,1206,1113,1227))
PIT=Polygon([(1109,1211),(1111,1203),(1115,1207),(1120,1209),(1125,1207),(1129,1202),(1131,1210),(1131,1222),(1128,1230),(1124,1225),(1120,1224),(1116,1225),(1112,1230),(1109,1222)])
F=F.difference(box(1111,1190,1200,1260))
F=max(getattr(F,'geoms',[F]),key=lambda g:g.area)
rockSW=Polygon([(747,1383),(753,1380),(757,1391),(762,1397),(758,1402),(747,1398),(745,1390)])
OUTP=Polygon([(1018,795),(1027,795),(1027,808),(1018,808)])
rocks=[rockSW]; big=[]
for i in F.interiors:
    p=Polygon(i)
    if p.intersects(OUTP) or p.area<60: continue
    (big if p.area>1000 else rocks).append(p)
def R(g,t): return set_precision(g.simplify(t),1)
shell=R(Polygon(F.exterior),1.5).difference(PIT)
shell=max(getattr(shell,'geoms',[shell]),key=lambda g:g.area)
big=[R(p,1.5) for p in big]; rocks=[rockSW]+[R(p,1.2) for p in rocks[1:]]
holes=big+rocks+[OUTP]
land=shell
# exits
cut={'exit-east-sarutabaruta-south':box(1428,880,1540,1020),'exit-east-sarutabaruta-north':box(1364,440,1439,570),'exit-giddeus':box(670,1007,760,1050)}
allcut=unary_union([box(1428,880,1600,1020),box(1364,440,1500,570),box(670,1007,760,1100)])
ctx={}
for k,b in cut.items():
    g=land.intersection(b); g=max(getattr(g,'geoms',[g]),key=lambda q:q.area); ctx[k]=[set_precision(g,1),None]
main=land.difference(allcut); main=set_precision(max(getattr(main,'geoms',[main]),key=lambda g:g.area),1)
tun={'exit-windurst-waters':[(1277,1072),(1283,1072),(1283,1112),(1275,1120),(1275,1126),(1269,1126),(1269,1117),(1277,1109)],
'exit-port-windurst':[(1136,1308),(1172,1308),(1180,1301),(1190,1301),(1190,1308),(1183,1308),(1175,1315),(1136,1315)],
'exit-balgas-dais':[(826,1199),(834,1199),(841,1201),(848,1198),(862,1197),(862,1203),(851,1204),(842,1208),(834,1205),(826,1205)]}
opening=[allcut.buffer(.6)]
for k,p in tun.items():
    P=Polygon(p); ctx[k]=[set_precision(P.difference(main),1),'yes']
    g=ctx[k][0]; ctx[k][0]=max(getattr(g,'geoms',[g]),key=lambda q:q.area)
    opening.append(P)
opening.append(PIT.buffer(.8))
FL=main
for h in holes: FL=FL.difference(h)
print('floor',FL.geom_type,FL.is_valid,FL.area)
def d(c,closed=False):
    c=[(round(x),round(y)) for x,y in c]
    o=[c[0]]
    for q in c[1:]:
        if q!=o[-1]: o.append(q)
    if closed and o[0]==o[-1]: o=o[:-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in o)+(' Z' if closed else '')
def dp(g):
    gs=getattr(g,'geoms',[g]); return ' '.join(d(r.coords,True) for q in gs for r in [q.exterior,*q.interiors])
G={}; n={'wall':0,'floor':0,'ledge':0,'slope':0}
def add(a,layer,cls,path,kind='wall',id=None,extra=''):
    if not id: n[kind]+=1; id=f'{kind}-{n[kind]}'
    G.setdefault(a,[]).append(f'<path id="{id}" class="{cls}" data-layer="{layer}"{extra} d="{path}"/>')
add('open-fields','floor-L0','rm-f-floor_field',dp(FL),'floor')
regs={'west-valley':box(600,400,880,1060),'starfall-fields':box(880,400,1700,1060),'south-fields':box(600,1060,1700,1700)}
line=main.exterior.difference(unary_union(opening))
if line.geom_type!='LineString': line=linemerge(line)
for k,b in regs.items():
    g=line.intersection(b)
    if g.geom_type!='LineString': g=linemerge([x for x in g.geoms if x.length>0 and x.geom_type=='LineString'])
    for l in getattr(g,'geoms',[g]):
        if l.length>3: add(k,'walls','rm-s-wall',d(l.coords))
def reg(p): return next(k for k,b in regs.items() if b.contains(p.representative_point()))
for p in big: add(reg(p),'walls','rm-s-wall',dp(p))
for p in rocks: add(reg(p),'walls','rm-s-wall',dp(p))
add('outpost','walls','rm-s-wall_built',dp(OUTP))
# ledges
L=lambda s:'M'+' L'.join(s.split())
def led(a,t,s): add(a,'walls','rm-s-wall',L(s),id='ledge-'+t)
led('west-valley','t4bed4','846,686 837,689 816,684 800,687 781,684 760,691 753,695 755,718 732,722 721,727 719,745 724,751')
led('west-valley','t4f204','724,751 722,769 723,782 706,785 689,788')
led('west-valley','t02101','689,788 688,797 689,806')
led('starfall-fields','tf30cf','940,846 944,860 940,879 944,893 946,906 959,910 973,910 976,923 975,937 979,948')
led('starfall-fields','tc0d7f','979,948 975,969 979,985')
led('starfall-fields','te8484','979,985 972,1006 978,1034 991,1038 1005,1038 1008,1050 1009,1064')
led('starfall-fields','tdd1e9','1134,939 1148,944 1169,948 1185,943 1198,947')
led('starfall-fields','t986d8','1198,947 1236,941 1233,926 1233,918 1248,913 1266,911')
led('south-fields','t62f5d','856,1168 863,1168 879,1164 895,1168 909,1171 911,1164 913,1152 916,1143')
led('south-fields','t525b3','916,1143 918,1137 926,1137 945,1140 967,1138')
add('starfall-fields','slopes','rm-s-slope',L('1094,728 1102,715 1112,705 1124,697 1138,692 1152,690 1166,692 1180,697 1192,705 1202,715 1210,728'),'ledge')
# pit
add('stone-circle','walls','rm-s-wall',dp(PIT),extra=' data-pit="1"')
add('stone-circle','context','rm-f-floor_field',L('1129,1202 1136,1197 1147,1191 1150,1180 1160,1188 1166,1202 1168,1216 1166,1230 1160,1244 1150,1252 1147,1241 1134,1233 1128,1230 1131,1222 1131,1210')+' Z','floor',extra=' data-covered="no"')
add('stone-circle','walls','rm-s-wall',L('1129,1202 1136,1197 1147,1191 1150,1180'),extra=' data-unreached="1"')
add('stone-circle','walls','rm-s-wall',L('1128,1230 1134,1233 1147,1241 1150,1252'),extra=' data-unreached="1"')
# exits
for k,(g,c) in ctx.items(): add(k,'context','rm-f-floor_built' if k in('exit-windurst-waters','exit-port-windurst') else 'rm-f-floor_field',dp(g),'floor',extra=f' data-covered="{c}"' if c else '')
# towers: ring open at the door, laid floor, stairs under it
import math
def ring(cx,cy,r,gap):   # gap: angle of door, map deg
    return [(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for a in range(gap+20,gap+341,20)]
for k,cx,cy,r,gap,st in [('northwest-tower',816,528,10,0,(785,525,806,531)),('southwest-tower',752,1360,10,270,(749,1370,755,1381)),('east-tower',1216,1024,11,0,(1185,1021,1205,1027))]:
    pts=ring(cx,cy,r,gap)
    add(k,'floor-L0','rm-f-floor_built',d(ring(cx,cy,r,gap)+[],True),'floor')
    add(k,'walls','rm-s-wall_built',d(pts))
    x0,y0,x1,y1=st
    add(k,'floor-L0','rm-f-paper',dp(box(*st)),'floor')
    for q in ([(x0,y0),(x1,y0)],[(x0,y1),(x1,y1)]) if x1-x0>y1-y0 else ([(x0,y0),(x0,y1)],[(x1,y0),(x1,y1)]): add(k,'walls','rm-s-trail',d(q))
exec(open('scratch/coast.py').read())
s=open('drawing.svg').read()
names={}
body=''.join(f'<g id="{a}" data-name="{NM.get(a) or a.replace("-"," ").title()}">\n'+'\n'.join(v)+'\n</g>\n' for a,v in G.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
print(n,len(FL.exterior.coords),{k:round(v[0].area) for k,v in ctx.items()})

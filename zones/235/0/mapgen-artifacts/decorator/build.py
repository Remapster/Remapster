import json,re,subprocess,sys
from shapely.geometry import *
from shapely.ops import unary_union
import subprocess as _s
S=_s.check_output(['git','show','d22a913:out/decor.svg'],text=True)
W={}
for m in re.finditer(r'<polyline id="([^"]+)"[^>]*points="([^"]+)"',open('drawing.svg').read()):
    W[m[1]]=[tuple(map(float,p.split(','))) for p in m[2].split()]
def fl(l): 
    return shape(json.loads(subprocess.check_output([sys.executable,'svgq.py','floor',l,'--json']))['geometry'])
floor=unary_union([fl('L0'),fl('L1'),fl('context')]).buffer(0)
f=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
def ring(c): return 'M'+' L'.join(f'{f(x)},{f(y)}' for x,y in list(c)[:-1])+' Z'
def pd(g):
    from shapely.geometry.polygon import orient
    ps=[g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']
    return ' '.join(ring(r.coords) for p in map(orient,ps) for r in [p.exterior,*p.interiors])
out={}
def add(area,x): out.setdefault(area,[]).append(x)
def path(area,i,d,cls,layer='landmarks'): add(area,f'<path id="{i}" data-layer="{layer}" class="{cls}" d="{d}"/>')
def circ(area,i,x,y,r,cls,layer='landmarks'): add(area,f'<circle id="{i}" data-layer="{layer}" class="{cls}" cx="{f(x)}" cy="{f(y)}" r="{f(r)}"/>')
def poly(area,i,pts,cls,layer='landmarks',tag='polygon'): add(area,f'<{tag} id="{i}" data-layer="{layer}" class="{cls}" points="{" ".join(f(x)+","+f(y) for x,y in pts)}"/>')
def arc(cx,cy,r,a0,a1,n=10):
    import math
    return [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/n)),cy+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
B,D,G='rm-s-building','rm-s-decoration','rm-f-building'
M='metalworks-passage'
# --- Metalworks, west body
outer=[(895,743)]+arc(612,799,56,-90,-180,8)+arc(612,865,56,180,90,8)+[(634,921)]
inner=[(1021,800),(1021,784)]+arc(1005,783,16,0,-90,4)+[(952,767),(905,757),(880,755)]+arc(612,799,44,-90,-180,8)+arc(612,865,44,180,90,8)+[(880,909),(905,907),(952,897)]+arc(1005,881,16,90,0,4)+[(1021,864)]
NC=[(697,744,23),(761,744,23)];SC=[(698,920,25),(762,920,25)]
tanks=[(695,622,29),(763,678,29)];small=[(808,716,9),(820,737,10)]
cut=unary_union([Point(x,y).buffer(r) for x,y,r in NC+SC+small])
def lines(area,i,pts,cls):
    g=LineString(pts).difference(cut)
    gs=[g] if g.geom_type=='LineString' else [q for q in g.geoms if q.length>3]
    for k,q in enumerate(gs): poly(area,f'{i}.{k+1}',q.coords,cls,tag='polyline')
lines(M,'metalworks.wall-outer',outer,B); lines(M,'metalworks.wall-inner',inner,D)
path(M,'metalworks.hall','M612,768 L790,772 C825,774 840,800 840,825 C840,851 825,876 790,878 L612,882 C585,882 570,858 570,825 C570,793 585,768 612,768 Z',B)
path(M,'metalworks.hall-roof','M652,783 C615,783 587,803 587,825 C587,848 615,866 652,866 C680,866 695,857 715,855 C735,858 745,858 760,856 C790,852 807,840 807,825 C807,806 790,792 750,791 C735,791 720,797 708,795 C695,790 680,783 652,783 Z',D)
add(M,f'<ellipse id="metalworks.hall-top" data-layer="landmarks" class="{D}" cx="652" cy="824" rx="39" ry="26"/>')
circ(M,'metalworks.vent-1',631,824,3,D);circ(M,'metalworks.vent-2',648,824,6,D)
path(M,'metalworks.nave-n','M816,780 L960,780 C978,780 988,793 993,809',B)
path(M,'metalworks.nave-s','M816,872 L960,872 C978,872 988,868 993,855',B)
path(M,'metalworks.nave-roof','M838,801 L918,801 Q939,801 939,825 Q939,848 918,848 L838,848',D)
for k,(x,y,r) in enumerate(NC+tanks+small): circ(M,f'metalworks.tower-{k+1}',x,y,r,B)
for k,(x,y,r) in enumerate(SC): path(M,f'metalworks.tower-s{k+1}',f'M{x-25},922 C{x-25},904 {x-12},895 {x},895 C{x+12},895 {x+25},904 {x+(25 if k==0 else 24)},922',B)
for k,q in enumerate(([(673,922),(676,931),(685,941),(698,944),(710,941),(719,931),(722,922)],[(737,922),(740,931),(749,941),(762,944),(774,941),(783,931),(786,922)])): path(M,f'metalworks.tower-foot{k+1}',pd(Polygon(q+[(q[-1][0]-1,916),(q[0][0]+1,916)]).buffer(-1.6,join_style='mitre')),'rm-f-paper')
poly(M,'metalworks.pipe-w',[(690,651),(690,722)],B,tag='polyline');poly(M,'metalworks.pipe-e',[(711,647),(711,725)],B,tag='polyline')
poly('coast','truss-n.1',[(503,563),(676,734)],B,tag='polyline');poly('coast','truss-n.2',[(485,602),(651,768)],B,tag='polyline')
poly('coast','truss-s.1',[(567,846),(364.5,1050.5)],B,tag='polyline');poly('coast','truss-s.2',[(596,879),(396,1077)],B,tag='polyline')
FOOT=[[(361,1047),(371,1057),(337,1092),(327,1082)],[(391,1072),(401,1082),(367,1116),(357,1106)]]
for k,q in enumerate(FOOT): poly('coast',f'truss-s.foot-{k+1}',q,B)
# --- Metalworks, east block
R='residential-south'
poly(R,'metalworks.east-wall',[(1209,755),(1492,755),(1516,780),(1516,884),(1492,909),(1209,909)],B,tag='polyline')
poly(R,'metalworks.east-inner',[(1084,800),(1097,800),(1097,783),(1102,772),(1114,767),(1487,767),(1504,785),(1504,879),(1487,897),(1114,897),(1102,892),(1097,881),(1097,862),(1084,862)],D,tag='polyline')
for k,(x,y) in enumerate([(1172,798),(1275,798),(1172,866),(1275,866)]): circ(R,f'metalworks.stack-{k+1}',x,y,28,B)
circ(R,'metalworks.great-stack',1416,831,50,B)
# --- fills
ROOM={'shop-277':'floor-3','shop-283':'floor-4','shop-274':'floor-16','shop-280':'floor-17','shop-281':'floor-18','shop-284':'floor-19','shop-278':'floor-20','shop-282':'floor-21'}
ALLW=unary_union([LineString(v) for k,v in W.items() if k.startswith(('wall','ledge')) and k not in ('wall-5','wall-6','wall-8','wall-9','wall-11','wall-12')])
def fill(area,i,pts):
    g=Polygon(pts).buffer(0).buffer(-1.6,join_style='mitre').difference(ALLW.buffer(1.6,cap_style='flat',join_style='mitre'))
    if i in ROOM: g=g.difference(LineString(W[ROOM[i]]).buffer(.8,cap_style='flat',join_style='mitre'))
    elif i.startswith('shop'): g=g.buffer(-1)
    g=unary_union([p for p in (g.geoms if g.geom_type!='Polygon' else [g]) if p.area>25])
    path(area,i,pd(g),G)
w=W
fill('north-plaza','gate-tower-w',w['wall-t2519c'][:-1]);fill('north-plaza','gate-tower-e',w['wall-t5d745'][:-1])
fill('north-plaza','shop-277',w['wall-t7d0b9']+[(1058,677),(1052,685),(1042,690)]+w['wall-tc2dca'][::-1])
fill('north-plaza','shop-283',w['wall-t010ef']+w['wall-t922ac'][::-1])
fill('market-square','shop-274',w['wall-t5f903']+w['wall-t9e672'][::-1][:0]+[] if 0 else w['wall-t9e672']+w['wall-t5f903'][::-1])
fill('gold-street','shop-280',w['wall-tdeca9'])
fill('gold-street','shop-281',w['wall-t159fa']+w['wall-t455d4'][::-1])
fill('gold-street','shop-284',w['wall-tcd647']);fill('gold-street','shop-278',w['wall-t8357c'])
fill('gold-street','shop-282',w['wall-t2178b']+w['wall-t59f09'][::-1])
for r,i in ((285,'floor-9'),(286,'floor-12'),(287,'floor-15')): fill('west-gate',f'shop-{r}',w[i])
fill('auction-house','auction-house.body',[(630,956),(645,972),(645,986),(606,986),(606,1114),(645,1114),(645,1127),(630,1142),(598,1143),(576,1139),(565,1131),(558,1120),(558,1101),(562,1088),(562,1011),(558,998),(559,979),(565,968),(576,960),(598,955)])
poly('auction-house','auction-house.wing-n',[(563,1004),(606,986)],D,tag='polyline');poly('auction-house','auction-house.wing-s',[(563,1095),(606,1114)],D,tag='polyline')
path('auction-house','auction-house.counter','M645,986 L650,1003 L654,1026 L655,1050 L654,1074 L650,1097 L645,1114 L637,1114 L642,1096 L646,1073 L647,1050 L646,1027 L642,1004 L637,986 Z',G+' '+B)
# fountain
circ('firewater-circle','fountain.ring',813,1050,79,'rm-s-detail');circ('firewater-circle','fountain.pool',813,1050,56,'rm-f-pond');circ('firewater-circle','fountain.statue',813,1050,8,B)
# tents, posts
import math
def box(cx,cy,a,b,t):
    c,s=math.cos(math.radians(t)),math.sin(math.radians(t));return [(cx+x*c-y*s,cy+x*s+y*c) for x,y in((-a,-b),(a,-b),(a,b),(-a,b))]
poly('market-square','tent-1',box(990,1131,13,9,-25),G+' '+B);poly('market-square','tent-2',box(1098,1178,13,9,-35),G+' '+B)
def octo(cx,cy,r): return arc(cx,cy,r,22.5,337.5,7)
poly('west-gate','gate-post-n',octo(518,1384,13),G+' '+B);poly('west-gate','gate-post-s',octo(566,1431,13),G+' '+B)
# --- water
metal=Polygon(outer+[(895,921)]).union(Polygon([(850,743),(1035,743),(1035,922),(850,922)]))
solid=[metal,floor.buffer(0)]+[Point(x,y).buffer(r) for x,y,r in NC+SC+small+tanks]+[Polygon(q) for q in FOOT]
def holes(g): return unary_union([Polygon(p.exterior) for p in ([g] if g.geom_type=='Polygon' else g.geoms)])
c=w['wall-te09bb']+w['wall-22']+w['wall-21']
i=next(k for k,p in enumerate(c) if p==(685,422))
nw=Polygon(c[i:]+[(511,1341),(560,1331),(626,1302),(700,1240),(740,1150),(760,900),(1000,740),(1240,740),(1240,449),(685,449)] if 0 else c[i+1:]+[(511,1341),(520,1350),(578,1365),(626,1330),(700,1250),(760,1170),(860,1100),(860,750),(1081,740),(1209,717),(1240,717),(1240,449),(685,449)]).buffer(0)
TER=[(1146,666),(1178,666),(1209,697),(1238,697),(1238,717),(1209,717)]
poly('residential-north','terrace.edge',TER,B,tag='polyline')
strips=[Polygon([(895,680),(1061,680),(1069,660),(1146,660),(1146,666)]+TER[1:]+[(1120,722),(1107,710),(1004,710),(992,722),(904,722)])]
nw=nw.difference(unary_union(solid+strips))
nw=unary_union([p for p in (nw.geoms if nw.geom_type=='MultiPolygon' else [nw]) if p.area>600])
s=w['wall-t87214'];q=w['wall-19']
sr=Polygon(s+[(902,1549),(1312,1549)]+q[2:]+[(1568,1200),(1100,1160),(880,1160),(740,1210),(720,1250),(640,1330),(600,1370),(610,1400),(575,1445)]).buffer(0)
b=w['wall-20'];pit=Polygon(b+[(1502,1037),(1466,1080),(1290,1080),(1130,1000),(975,1004),(960,1025),(956,1070),(900,1070),(900,985),(935,950),(1120,940)]).buffer(0)
can=Polygon([(905,1062),(1120,1085),(1140,1085),(1300,1160),(1632,1160),(1632,1190),(1290,1190),(1130,1118),(1057,1118),(970,1118),(985,1180),(962,1202),(915,1210),(850,1195),(850,1150),(905,1100)])
raised=Polygon(w['wall-t4e5ed']+w['wall-tbad5f'][::-1]).buffer(0)
shops=unary_union([Polygon(w[k]) for k in('wall-4',)]).buffer(0) if 0 else Polygon()
slots=Polygon()
def clean(g,minA): 
    ps=[p for p in(g.geoms if g.geom_type!='Polygon' else [g]) if p.geom_type=='Polygon' and p.area>minA]
    return unary_union([Polygon(p.exterior,[h for h in p.interiors if Polygon(h).area>60]) for p in ps]).simplify(.5)
sub=floor.union(slots)
for i,a,g in(('water.river-north','coast',nw),('water.river-south','galkan-bridge',sr.difference(sub.union(can))),('water.pit','market-square',pit.difference(sub.union(raised))),('water.canal','gold-street',can.difference(sub))):
    g=clean(g,400);print(i,g.geom_type,g.bounds,round(g.area))
    path(a,i,pd(g),'rm-f-water_city','water')
for a,x in out.items():
    x.sort(key=lambda t:'data-layer="water"' not in t)
    S=re.sub(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+'\n'.join(x)+'\n',S)
open('out/decor.svg','w').write(S)

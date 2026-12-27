import sys,re,math
sys.path.insert(0,'.')
import numpy as np, shapely, subprocess
from shapely.geometry import Polygon,LineString,Point,box
from shapely.ops import unary_union
import measure
f,k,o=measure.heights('caves',0,0,2048,2048)
m=np.isfinite(f)
P=measure.mask_polygon(m,k,o)
# burrows (lead nowhere), door frames and scraps past the cut
cuts=[Polygon([(1791,1705),(1830,1705),(1830,1740),(1791,1738)]),Polygon([(1786,1772),(1825,1755),(1825,1782),(1788,1784)]),
 box(1674,1824,1706,1860),Polygon([(1738,1816),(1750,1822),(1750,1862),(1715,1862)]),Polygon([(1750,1828),(1766,1828),(1762,1862),(1745,1862)]),
 box(1040,1380,1088,1500),box(1100,1760,1400,1800),box(1856,1780,1900,1870)]
P=P.difference(unary_union(cuts))
P=max(P.geoms,key=lambda g:g.area) if P.geom_type=='MultiPolygon' else P
def smooth(p,r=3.5):
    p=p.buffer(-1.5-r,quad_segs=4).buffer(2*r,quad_segs=4).buffer(-r,quad_segs=4); return p
main=smooth(box(300,-50,1000,-1).buffer(0).union(P)) if 0 else None
S=smooth(P.buffer(0))
# plank chamber is a piece of its own when the smoothing parts it
S=unary_union([g for g in getattr(S,'geoms',[S]) if g.area>3000])
S=S.simplify(1.6)
S=Polygon(S.exterior,[h for h in S.interiors if Polygon(h).area>1500]) if S.geom_type=='Polygon' else S
assert S.geom_type=='Polygon',[g.bounds for g in S.geoms]
# re-extend to the data's edge at the passages (the shrink moved those edges in)
ext=[box(1647,1240,1681,1253),box(1723,1278,1740,1346),box(1851,1808,1870,1839),box(1080,1425,1093,1456),box(1136,1755,1169,1770),box(1264,1755,1297,1770)]
S=S.union(unary_union(ext)).simplify(1.5)
# half planes: map | context
ang=math.radians(-27.3); d=np.array([math.cos(ang),math.sin(ang)]); c=np.array([1703,423.]); n=np.array([-d[1],d[0]])
def slab(a,b): return Polygon([c+d*a-n*60,c+d*b-n*60,c+d*b+n*60,c+d*a+n*60])
north=box(400,-50,1000,174)
beyond=slab(0,400).intersection(box(1650,300,1900,480))
F=S.difference(unary_union([north,beyond,box(1500,1200,1800,1248),box(1728,1200,1800,1400),box(1856,1700,2000,1900),box(1000,1400,1088,1500),box(1100,1760,1400,1900)]))
F=max(F.geoms,key=lambda g:g.area) if F.geom_type!='Polygon' else F
ctxN=S.intersection(box(700,122,840,174)); ctxE=S.intersection(slab(0,62))
def rnd(cs):
    q=[(int(round(x)),int(round(y))) for x,y in cs]
    return [c for i,c in enumerate(q) if i==0 or c!=q[i-1]]
rings=[rnd(F.exterior.coords)]+[rnd(h.coords) for h in F.interiors]
def onopen(a,b):
    def t(fn): return fn(a) and fn(b)
    lin=lambda p:abs(float(np.dot(np.array(p)-c,d)))<1.6 and abs(p[0]-1703)<45
    return (t(lambda p:p[1]==174) or t(lambda p:p[1]==1248) or t(lambda p:p[0]==1728) or t(lambda p:p[0]==1856) or
      t(lambda p:p[0]==1088) or t(lambda p:p[1]==1760) or t(lin))
FP=Polygon(rings[0],rings[1:]); print('valid',FP.is_valid,len(rings),sum(map(len,rings)))
# traced ids
W=open('walls.svg').read(); tr={}
for i,t,dd in re.findall(r'<path id="(wall-t\w+)"[^>]*data-trace="([^"]+)"[^>]* d="([^"]+)"',W):
    pts=[tuple(map(float,x.split(','))) for x in re.findall(r'-?[\d.]+,-?[\d.]+',dd)]
    if 'caves' in t and len(pts)>1 and LineString(pts).length>75: tr[i]=LineString(pts)
def near(a,b):
    s=LineString([a,b]); q=[s.interpolate(x,normalized=True) for x in(.2,.5,.8)]
    v=[(sum(l.distance(p) for p in q)/3,i) for i,l in tr.items()]
    v=min(v); return v[1] if v[0]<8 else None
AREAS=[('plank-chamber','Plank Chamber',box(330,600,460,800)),('norg-way','Way to Norg',box(560,-10,962,560)),
('west-caves','West Caves',box(230,560,860,1090)),('jungle-way','Way to Yuhtunga Jungle',box(1560,340,1830,690)),
('upper-ring','Upper Ring',box(1130,620,1600,975)),('south-chamber','South Chamber',box(1080,1410,1425,1770)),
('east-ring','East Ring',box(1480,1230,1770,1580)),('south-east-chamber','South-east Chamber',box(1425,1500,1870,1860)),
('central-caves','Central Caves',box(0,-50,2048,2048))]
def area(p): return next(a for a,_,b in AREAS if b.contains(Point(p)))
out={a:[] for a,_,_ in AREAS}; used=set(); n_=[0]
def d_(pts,z=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if z else '')
def uid(base):
    if base and base not in used: used.add(base); return base
    n_[0]+=1; return f'wall-{n_[0]}'
def wall(pts,id=None,cls='rm-s-wall',a=None,layer='walls',x=''):
    a=a or area(pts[len(pts)//2]); id=uid(id)
    out[a].append(f'<path id="{id}" class="{cls}" data-layer="{layer}"{x} d="{d_(pts)}"/>')
def built(a,b):
    x,y=(a[0]+b[0])/2,(a[1]+b[1])/2
    return 610<y<786 and 330<x<460 and (x<392 or y<691)
for r in rings:
    seg=[(r[i],r[i+1]) for i in range(len(r)-1)]
    keys=[None if onopen(a,b) else (near(a,b),built(a,b),area(((a[0]+b[0])/2,(a[1]+b[1])/2))) for a,b in seg]
    # start at a change
    st=next((i for i in range(len(seg)) if keys[i]!=keys[i-1]),0)
    seg=seg[st:]+seg[:st]; keys=keys[st:]+keys[:st]
    runs=[]
    for s,q in zip(seg,keys):
        if runs and runs[-1][0]==q: runs[-1][1].append(s[1])
        else: runs.append([q,[s[0],s[1]]])
    ch=True
    while ch:
        ch=False
        for i,(q,p) in enumerate(runs):
            if q is None or LineString(p).length>=70: continue
            for j in(i-1,i+1):
                if 0<=j<len(runs) and runs[j][0] and runs[j][0][1]==q[1]:
                    if j<i: runs[j][1]+=p[1:]
                    else: runs[j][1]=p+runs[j][1][1:]
                    del runs[i]; ch=True; break
            if ch: break
    for q,p in runs:
        if q: wall(p,q[0],'rm-s-wall_built' if q[1] else 'rm-s-wall',q[2])
rl=unary_union([LineString(r) for r in rings])
def snap(p):
    q=rl.interpolate(rl.project(Point(p))); return (round(q.x),round(q.y))
Wd=[(1240,1453),(1245,1476),(1245,1508),(1240,1520),(1242,1534),(1268,1587),(1284,1612),(1295,1624),(1295,1636),(1289,1648),(1268,1653),(1251,1660),(1235,1671),(1226,1684)]
Ed=[(1338,1451),(1324,1466),(1307,1477),(1292,1482),(1279,1481),(1268,1494),(1265,1506),(1270,1512),(1279,1524),(1277,1551),(1281,1574),(1287,1581),(1304,1589),(1318,1606),(1317,1636),(1317,1655),(1319,1673),(1321,1684)]
Wd[0]=snap(Wd[0]);Wd[-1]=snap(Wd[-1]);Ed[0]=snap(Ed[0]);Ed[-1]=snap(Ed[-1])
sc='south-chamber'
wall(Wd,'ledge-t5b001',a=sc); wall(Ed,'ledge-1',a=sc)
wr=[(1240,1520),(1232,1526),(1229,1537),(1233,1550),(1241,1567),(1242,1590),(1247,1604),(1262,1611),(1275,1617),(1284,1612)]
er=[(1270,1512),(1285,1516),(1300,1519),(1309,1525),(1320,1537),(1330,1567),(1327,1586),(1318,1593),(1310,1595),(1304,1589)]
wall(wr,'ledge-t25a07',a=sc); wall(er,'ledge-t295ee',a=sc)
hw=Polygon(wr+[(1268,1587),(1242,1534)]); he=Polygon(er+[(1287,1581),(1281,1574),(1277,1551),(1279,1524)])
for i,p in((1,[(1245,1482),(1256,1487),(1274,1486)]),(2,[(1243,1512),(1270,1512)]),(3,[(1284,1612),(1318,1612)]),(4,[(1289,1648),(1303,1646),(1317,1651)])):
    wall(p,None,a=sc,layer='walls-hidden')
# east ledge
el=[(1641,1286),(1648,1290),(1654,1299),(1659,1305),(1661,1315),(1669,1325),(1675,1333),(1686,1346)]
el[0]=snap(el[0]);el[-1]=snap(el[-1]); wall(el,'ledge-t1027a',a='east-ring')
# green hollow in the central caves
# rim ends on the wall, pool runs to the wall
rim=[(1053,889),(1043,897),(1034,908),(1026,925),(1035,944),(1043,959),(1055,969)]
rim[0]=snap(rim[0]);rim[-1]=snap(rim[-1]); wall(rim,'ledge-t68c4f',a='central-caves')
hp=Polygon(rim+[(1120,975),(1120,885)])
# plank deck edge
dk=[(436,691),(409,691),(409,750),(391,750),(391,770),(398,781)]
dk[0]=snap(dk[0]);dk[-1]=snap(dk[-1]) # 0.9 yalm step: walked over, no ledge
rock=Polygon(dk+[(470,790),(470,691)]); deck=box(320,590,470,786).difference(rock)
# door frames
for id,x,y,h in(('_4w0',1024,736,1),('_4w1',320,1056,0),('_4w2',384,864,1),('_4w3',1088,1440,0),('_4w4',1152,1760,1),('_4w5',1856,1824,0),('_4wa',1280,1376,1)):
    L=LineString([(x-40,y),(x+40,y)] if h else [(x,y-40),(x,y+40)])
    # just inside the edge for the doors at the cut
    q=FP.buffer(.6).intersection(L); q=min(getattr(q,'geoms',[q]),key=lambda g:g.distance(Point(x,y)))
    b=[round(v) for v in q.bounds]; print(id,b)
    A=[[(b[0],y),(x-8,y)],[(x+8,y),(b[2],y)]] if h else [[(x,b[1]),(x,y-8)],[(x,y+8),(x,b[3])]]
    for p in A: 
        if LineString(p).length>1: wall(p,None)
G=FP.difference(unary_union([hw,he,hp]))
def pd(g):
    r=[]
    for p in getattr(g,'geoms',[g]):
        if p.geom_type=='Polygon' and p.area>20: r+=[d_(rnd(q.coords)[:-1],True) for q in [p.exterior,*p.interiors]]
    return ' '.join(r)
fn=[0]
def floor(a,g,cls,layer='floor-L0',x=''):
    fn[0]+=1; out[a].insert(0,f'<path id="floor-{fn[0]}" class="{cls}" data-layer="{layer}"{x} fill-rule="evenodd" d="{pd(g)}"/>')
floor('central-caves',G.difference(deck),'rm-f-floor_field')
floor('plank-chamber',G.intersection(deck),'rm-f-floor_built')
floor(sc,Polygon([(1245,1486),(1274,1486),(1268,1494),(1265,1506),(1270,1512),(1243,1512),(1245,1508)]),'rm-f-floor_field','floor-L1')
floor(sc,Polygon([(1284,1612),(1295,1624),(1295,1636),(1289,1648),(1317,1651),(1317,1636),(1318,1612)]),'rm-f-floor_field','floor-L1')
def span(fix,ax):
    v=[p[1-ax] for r in rings for p in r if p[ax]==fix[0] and fix[1]<=p[1-ax]<=fix[2]]; print(fix,v); return min(v),max(v)
def ctx(a,g,x=''): floor(a,g,'rm-f-floor_field','context',x)
NO=' data-covered="no"'
ctx('norg-way',ctxN,NO);ctx('jungle-way',ctxE)
a,b=span((1248,1600,1720),1);ctx('east-ring',box(a,1208,b,1248))
a,b=span((1728,1240,1400),0);ctx('east-ring',box(1728,a,1768,b))
a,b=span((1856,1780,1860),0);ctx('south-east-chamber',box(1856,a,1896,b))
a,b=span((1088,1400,1480),0);ctx(sc,box(1048,a,1088,b),NO)
a,b=span((1760,1100,1200),1);ctx(sc,box(a,1760,b,1800))
a,b=span((1760,1230,1330),1);ctx(sc,box(a,1760,b,1800))
head=subprocess.run(['git','show','6a5d861:out/drawing.svg'],capture_output=True,text=True).stdout or open('drawing.svg').read()
body='\n'.join(f'<g id="{a}" data-name="{nm}">\n'+'\n'.join(sorted(out[a],key=lambda s:'floor-' not in s[:16]))+'\n</g>' for a,nm,_ in AREAS)
open('out/drawing.svg','w').write(head.replace('</svg>',body+'\n</svg>'))

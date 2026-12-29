import sys,re,math;sys.path.insert(0,'scratch')
from base import *
from shapely.geometry import *
from shapely.ops import split,unary_union,linemerge,polygonize
from shapely import set_precision
from collections import defaultdict
dt=nd.distance_transform_edt
lab=np.load('scratch/lab.npy');h=np.load('scratch/h.npy');hh=np.nan_to_num(h,nan=99)
def box_(m,x0,y0,x1,y1,v): m[int(y0*4):int(y1*4),int(x0*4):int(x1*4)]=v
def smooth(m,s=4): return nd.gaussian_filter(m.astype('f4'),s)>.5
def close(m,r): return dt(dt(~m)<=r)>r
def polys(m,tol,amin=60):
    # pixel-edge rings traced from the mask
    m=np.pad(m,1);H,W=m.shape;segs={}
    out=defaultdict(list)
    a=m[1:,:]!=m[:-1,:];ys,xs=np.where(a)
    for y,x in zip(ys,xs):
        if m[y,x]: out[(x+1,y+1)].append((x,y+1))     # in above
        else: out[(x,y+1)].append((x+1,y+1))
    a=m[:,1:]!=m[:,:-1];ys,xs=np.where(a)
    for y,x in zip(ys,xs):
        if m[y,x]: out[(x+1,y)].append((x+1,y+1))
        else: out[(x+1,y+1)].append((x+1,y))
    rings=[]
    while out:
        s=next(iter(out));p=s;r=[s]
        while True:
            q=out[p].pop()
            if not out[p]: del out[p]
            r.append(q);p=q
            if p==s: break
        if len(r)>40: rings.append(Polygon([((x-1)/4,(y-1)/4) for x,y in r]).buffer(0))
    rings=[r for r in rings if r.area>amin];rings.sort(key=lambda r:-r.area)
    res=None
    for r in rings: res=r if res is None else res.symmetric_difference(r)
    return res.simplify(tol)
F=np.isin(lab,[1,24,122,220,394,771,854])
low=(hh>22)&(hh<29)&(np.load('scratch/slope.npy')<36);lm=np.zeros_like(low);box_(lm,812,612,915,722,1);F|=low&lm
box_(F,1230,1486,1235,1506,1)
box_(F,554,906,570,912,1)
P=np.isin(lab,[650,889])
p1=(hh<26);b=np.zeros_like(P);box_(b,650,586,722,660,1);P|=p1&b
F&=~P
FF=dt(~F)<=11;PP=(dt(~P)<=9)&~FF
U=close(FF|PP,18)
BR={'west':(712,828,758,835),'north':(1036,767,1043,832),'south':(1164,896,1171,958),'southwest':(732,1022,739,1080)}
box_(U,718,815,753,848,0);box_(U,1025,775,1055,822,0);box_(U,1150,903,1185,951,0);box_(U,720,1028,755,1073,0)
U=smooth(U,5)
# ponds, widened past the outer edge
B5=np.zeros_like(U);box_(B5,914,1276,948,1283,1)
Pm=smooth((PP|close(P|PP,14))&~(dt(~F)<=5)|B5,4)
Pm=Pm|((dt(~Pm)<=20)&~U)
up=polys(U,1.3,100);pp=polys(Pm,1.0,100)
up=up.buffer(0);pp=pp.buffer(0)
rnd=lambda g:set_precision(g,1)
BRb=[box(*v) for v in BR.values()]
up=unary_union([up]+BRb)
# small free-standing holes are trees, posts and huts: floor runs on
if up.geom_type=='Polygon': up=MultiPolygon([up])
up=MultiPolygon([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>400]) for p in up.geoms if p.area>150])
b5=box(914,1276,948,1283)
fl=up.difference(pp).union(b5)
fl=MultiPolygon([p for p in fl.geoms if p.area>150]) if fl.geom_type!='Polygon' else MultiPolygon([fl])
CUT=[((940,662),(940,695)),((738,733),(766,733)),((735,824),(735,840)),((672,985),(698,985)),((800,1122),(800,1148)),((1028,800),(1052,800)),((1155,928),(1180,928)),((1000,1055),(1000,1082)),((1122,1055),(1148,1055)),((836,1118),(860,1118)),((1025,1250),(1055,1250)),((928,1375),(960,1375)),((765,1282),(765,1306)),((712,1385),(765,1385)),((742,1476),(742,1500)),((930,1510),(962,1510)),
 # tunnel mouths and zone lines
 ((768,488),(768,502)),((737,455),(737,472)),((1000,576),(1015,576)),((800,772),(826,772)),((608,870),(608,888)),((584,902),(600,902)),((1280,708),(1280,728)),((1222,768),(1240,768)),((778,1376),(794,1376)),((778,1440),(794,1440)),((672,1545),(672,1560)),((736,1605),(736,1622)),((936,1632),(954,1632)),((552,1344),(570,1344)),((520,1314),(536,1314)),((1216,1476),(1216,1494)),((1251,1510),(1251,1530))]
net=unary_union([fl.boundary]+[LineString(c) for c in CUT])
from shapely.ops import polygonize
pcs=[p for p in polygonize(net) if fl.contains(p.representative_point())]
print(len(pcs),'pieces')
# whole px, vertices noded first
nodes=unary_union([p.boundary for p in pcs])
pcs2=[]
for p in pcs:
    q=set_precision(p,1)
    for g in (q.geoms if hasattr(q,'geoms') else [q]):
        if g.area>60: pcs2.append(g)
        else: print('drop',g.wkt[:80],g.area)
COV=[((737,455),(768,502)),((960,530),(1015,576)),((806,740),(846,772)),((584,870),(608,902)),((1222,708),(1280,768)),((778,1376),(826,1440)),((672,1545),(736,1622)),((936,1632),(990,1680)),((520,1314),(570,1344)),((1216,1476),(1251,1530))]
CTX=[((680,440),(737,475)),((520,902),(600,930)),((505,1255),(536,1314)),((1251,1505),(1310,1540))]
def kind(p):
    c=p.representative_point();x,y=c.x,c.y
    for (a,b),(d,e) in CTX:
        if a<=x<=d and b<=y<=e: return 'ctx'
    for (a,b),(d,e) in COV:
        if a<=x<=d and b<=y<=e and p.area<1000: return 'cov'
    return 'floor'
AREAS={'ludiwa-spring':(720,560),'north-glade':(1000,680),'west-bank':(760,790),'west-fort':(680,870),'river-camp':(690,1030),'bridge-landing':(760,1090),'isle':(1190,850),'east-fort':(1350,740),'central-glade':(900,1040),'south-bank':(1100,1000),'east-vale':(1110,1110),'lake-jaroia':(830,1200),'northwest-hollow':(680,1310),'southwest-fort':(560,1430),'memjar-spring':(860,1540),'southeast-vale':(1010,1420)}
def area(p):
    for k,v in AREAS.items():
        if p.contains(Point(v)): return k
    c=p.representative_point();best=min(((q.distance(p)+q.centroid.distance(c)*1e-3),k) for q,k in named);return best[1]
named=[]
for p in pcs2:
    for k,v in AREAS.items():
        if p.contains(Point(v)): named.append((p,k))
print('areas',sorted(k for _,k in named),'missing',set(AREAS)-{k for _,k in named})
els=defaultdict(list);edges=defaultdict(list)
def d(pts,z=False): return 'M'+' L'.join(f'{int(round(x))},{int(round(y))}' for x,y in pts)+(' Z' if z else '')
nf=0
for p in pcs2:
    k=kind(p);a=area(p);nf+=1
    path=' '.join(d(r.coords[:-1],True) for r in [p.exterior,*p.interiors])
    cls='rm-f-floor_field' if k!='cov' else 'rm-f-paper'
    els[a].append((0,f'<path id="floor-{nf}" class="{cls}" data-layer="{"context" if k=="ctx" else "floor-L0"}" fill-rule="evenodd" d="{path}"/>'))
    print(nf,k,a,round(p.area),[round(v) for v in p.bounds])
    for r in [p.exterior,*p.interiors]:
        c=[(round(x),round(y)) for x,y in r.coords]
        for s,t in zip(c,c[1:]): edges[frozenset((s,t))].append((k,a))
ur=up.boundary
walls=defaultdict(list)
for e,o in edges.items():
    if len(o)>1: continue
    k,a=o[0];s,t=tuple(e)
    if k=='ctx': continue
    L=LineString([s,t]);m=L.interpolate(.5,normalized=True)
    onb5=b5.boundary.distance(m)<.8 and 916<m.x<946
    if onb5 or m.distance(ur)>1.6: continue           # a pond's shore
    if any(LineString([(round(q[0]),round(q[1])) for q in c]).distance(Point(s))<1.5 and LineString([(q[0],q[1]) for q in c]).distance(Point(t))<1.5 for c in CUT): continue
    kk='trail' if k=='cov' else 'built' if onb5 or any(b.boundary.distance(m)<.8 and not (min(s[0],t[0])==max(s[0],t[0]) and b.bounds[2]-b.bounds[0]>20) for b in BRb) and min(b.distance(m) for b in BRb)<1 else 'nat'
    walls[kk,a].append(L)
rim=ur.intersection(pp.buffer(.3)).difference(b5.buffer(1))
RIM=[l for l in (linemerge(rim).geoms if rim.geom_type!='LineString' else [rim]) if l.length>20]
print('rim',[[round(v) for v in l.bounds] for l in RIM])
lines=[]
for l in RIM:
    c=[(round(x),round(y)) for x,y in l.coords]
    pt={q for e in edges for q in e}
    for i in (0,-1):
        q=min(pt,key=lambda q:math.dist(q,c[i]))
        if math.dist(q,c[i])<8: c[i]=q
    lines.append(['nat','ludiwa-spring' if c[0][1]<800 else 'lake-jaroia',LineString(c)])
for (k,a),g in walls.items():
    m=linemerge(MultiLineString(g)) if len(g)>1 else g[0]
    for l in (m.geoms if hasattr(m,'geoms') else [m]): lines.append([k,a,l])
import pickle;pickle.dump((lines,dict(els),up,pp,nf,pcs2),open('scratch/b.pkl','wb'))
print(len(lines),[ (k,a,round(l.length)) for k,a,l in lines if l.length<12])

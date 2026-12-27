import sys,os,re
sys.path.insert(0,os.getcwd())
import numpy as np, measure
from scipy import ndimage as nd
from shapely.geometry import *
from shapely.ops import unary_union, linemerge
from shapely import set_precision
import shapely
U0,V0=416,536
d=np.load('scratch/d.npz');h=d['h'];m=np.load('scratch/m.npy')
hh=np.nan_to_num(h,nan=-99)

bz=np.zeros(hh.shape,bool)
for x0,y0,x1,y1 in [(563,1330,600,1398),(940,1380,1004,1421),(1064,1350,1140,1389),(1250,1350,1328,1389)]: bz[(y0-V0)*4:(y1-V0)*4,(x0-U0)*4:(x1-U0)*4]=1
gnd=(hh>0)|(bz&(hh>-.35))
P=measure.mask_polygon(m[::2,::2],2,(U0,V0))
L=measure.mask_polygon(gnd[::2,::2],2,(U0,V0))
N=measure.mask_polygon(~np.isfinite(h)[::2,::2],2,(U0,V0))
polys=lambda s:[p for p in getattr(s,'geoms',[s]) if p.geom_type=='Polygon']
def ints(s): return unary_union([p.buffer(0) for p in polys(shapely.transform(s,np.round))])
# land: smooth, no specks, no holes (the puddles and pits inside the land are not shore)
L=L.buffer(-2.5).buffer(5).buffer(-2.5).simplify(1.2)
L=unary_union([Polygon(p.exterior) for p in polys(L) if p.area>200])
L=ints(L.union(Polygon([(1028,1400),(1058,1400),(1057,1424),(1046,1433),(1036,1446),(1028,1450)])))
rocks=[p for p in polys(L) if p.area<900]
land=unary_union([p for p in polys(L) if p.area>=900])
P=P.intersection(land)
P=P.buffer(.5)
wide=P.buffer(-6).buffer(6.5)
P=unary_union([P.buffer(1),P.difference(wide).buffer(2.6)])
P=unary_union([P]+[LineString(c).buffer(w) for c,w in [([(844,1346),(842,1358),(824,1364),(808,1366),(799,1376)],5.5),
([(748,730),(747,756)],5),([(1128,850),(1150,852)],5),([(1112,1364),(1122,1378),(1136,1388)],6),([(1280,1364),(1270,1378),(1256,1388)],6)]])
EX=[('z7a0',[(1197,730),(1205,724),(1206,707),(1213,696),(1228,690)],[(1228,690),(1256,674)]),
('z7a2',[(1040,1132),(1022,1131),(1010,1123),(1006,1117)],[(1006,1117),(1003,1109),(999,1098),(994,1093),(988,1096)]),
('z7a4',[(647,859),(658,852),(662,842),(661,832),(652,821),(636,816)],[(636,816),(607,802)]),
('z7a6',[(590,1262),(581,1270),(579,1285),(572,1295),(565,1299)],[(565,1299),(555,1302),(547,1304),(542,1308),(541,1315)])]
MOUTH={'z7a0':1,'z7a2':1,'z7a4':1,'z7a6':1}
for k,c,x in EX: P=P.difference(LineString(c[1:]).buffer(7,cap_style='flat')).union(LineString(c[:2]).buffer(5,cap_style='flat'))
near=land.boundary.buffer(5)
P=P.union(P.buffer(4).intersection(near)).intersection(land)
P=P.buffer(-1.5).buffer(3).buffer(-1.5)
P=unary_union([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>120]) for p in polys(P) if p.area>150]).simplify(.8)
P=ints(P.intersection(land))
P=unary_union([p for p in polys(P) if p.area>150])
E=[]
fmt=lambda pts,close=False:'M'+' L'.join(f'{round(x)},{round(y)}' for x,y in pts)+(' Z' if close else '')
def ringd(p): return ' '.join(fmt(r.coords[:-1],True) for r in [p.exterior,*p.interiors])
def lines(s): return [l for l in getattr(s,'geoms',[s]) if l.geom_type=='LineString' and l.length>0]
C=[] # (kind, geom, xml)
cov=[]
LAND=sorted(polys(land),key=lambda p:-p.area)
def area(gm):
    i=min(range(len(LAND)),key=lambda i:LAND[i].distance(gm.representative_point())); return i
def add(gm,xml): E.append((area(gm),xml))
F=polys(P)
for p in F: add(p,f'<path id="auto" class="rm-f-floor_field" data-layer="floor-L0" d="{ringd(p)}"/>')
coast=land.boundary
mouths=[]; TS=[]
for k,c,x in EX:
    ln=LineString(c[1:]); q=ints(ln.buffer(5,cap_style='flat',join_style='round',quad_segs=2)).simplify(.5)
    mouths.append(Point(c[1]).buffer(6.5))
    add(q,f'<path id="auto" class="rm-f-paper" data-layer="floor-L0" d="{ringd(q)}"/>')
    for s in (5,-5):
        o=ln.offset_curve(s,join_style='round',quad_segs=2).simplify(.4)
        TS.append(tuple(np.round(o.coords[0])))
        add(o,f'<path id="auto" class="rm-s-trail" data-layer="walls" d="{fmt(o.coords)}"/>')
    cx=LineString(x).buffer(5,cap_style='flat',quad_segs=2).simplify(.4)
    add(Point(x[0]),f'<path id="auto" class="rm-f-floor_field" data-layer="context" data-covered="yes" d="{ringd(cx)}"/>')
M=unary_union([Point(c[1]).buffer(5.6) for k,c,x in EX])
for p in F:
    for r in [p.exterior,*p.interiors]:
        segs=[LineString(z) for z in zip(r.coords[:-1],r.coords[1:])]
        def kind(s):
            if M.contains(s.interpolate(.5,True)) and M.buffer(1).contains(s): return 'mouth'
            if coast.distance(s.interpolate(.5,True))<1 and all(coast.distance(Point(q))<1.3 for q in s.coords): return 'shore'
            return 'wall'
        ks=[kind(s) for s in segs]
        st=next((i for i in range(len(ks)) if ks[i]!=ks[i-1]),0)
        i=0;n=len(ks)
        while i<n:
            j=i;kd=ks[(st+i)%n]; pts=[segs[(st+i)%n].coords[0]]
            while j<n and ks[(st+j)%n]==kd: pts.append(segs[(st+j)%n].coords[1]); j+=1
            i=j
            if kd=='mouth': continue
            cl='rm-s-wall' if kd=='wall' else 'rm-s-water_edge'
            closed=pts[0]==pts[-1]
            if not closed:
                for e in (0,-1):
                    c=min(TS,key=lambda t:np.hypot(t[0]-pts[e][0],t[1]-pts[e][1]))
                    if 0<np.hypot(c[0]-pts[e][0],c[1]-pts[e][1])<7: pts[e]=c
            add(LineString(pts),f'<path id="auto" class="{cl}" data-layer="walls" d="{fmt(pts[:-1] if closed else pts,closed)}"/>')
# coast away from the floor and from the ends of the data
fb=P.boundary.intersection(coast.buffer(1.3))
bare=coast.difference(N.buffer(4).difference(unary_union([box(1348,1354,1362,1425),box(950,588,984,602),box(1400,1118,1412,1155)]))).difference(unary_union([box(695,700,716,712),box(1111,670,1122,693),box(944,608,956,616),box(780,1500,870,1512)])).difference(P.buffer(1.5))
bare=linemerge(bare) if bare.geom_type!='LineString' else bare
fv=np.array([q for p in F for r in [p.exterior,*p.interiors] for q in r.coords])
for l in lines(bare):
    if l.length<8: continue
    pts=[tuple(np.round(q)) for q in l.coords]
    closed=pts[0]==pts[-1]
    if not closed:
        for e in (0,-1):
            dd=np.hypot(*(fv-np.array(pts[e])).T); i=dd.argmin()
            if dd[i]<7: pts[e]=tuple(fv[i])
    q=[pts[0]]+[b for a,b in zip(pts,pts[1:]) if a!=b]
    add(LineString(q),f'<path id="auto" class="rm-s-wall" data-layer="walls" d="{fmt(q[:-1] if closed else q,closed)}"/>')
sw=LineString([(524,1440),(528,1462),(545,1481),(572,1493),(601,1487),(634,1496),(668,1485),(702,1490),(738,1484),(768,1500),(798,1519),(828,1523),(848,1514),(860,1500)])
add(LAND[0],f'<path id="auto" class="rm-s-wall" data-layer="walls" d="{fmt(sw.coords)}"/>')
for r in rocks: add(r,f'<path id="auto" class="rm-s-wall" data-layer="walls" d="{ringd(r)}"/>')
for i,p in enumerate(LAND): print(i,[round(v) for v in p.bounds],round(p.area))
print('floors',[([round(v) for v in p.bounds],round(p.area),len(p.exterior.coords)) for p in F]); print('rocks',len(rocks))
import json
names=json.load(open('scratch/names.json')) if os.path.exists('scratch/names.json') else {}
t=open('drawing.svg').read().replace('</svg>','')
cnt={'floor':0,'wall':0}
for i in range(len(LAND)):
    nm=names.get(str(i),f'Land {i}'); t+=f'<g id="{nm.lower().replace(" ","-")}" data-name="{nm}">\n'
    for a,x in E:
        if a!=i: continue
        kd='floor' if 'rm-f-' in x else 'wall'; cnt[kd]+=1; t+=x.replace('"auto"',f'"{kd}-{cnt[kd]}"')+'\n'
    t+='</g>\n'
extra=open('scratch/extra.txt').read() if os.path.exists('scratch/extra.txt') else ''
open('out/drawing.svg','w').write(t+extra+'</svg>\n'); print(cnt)

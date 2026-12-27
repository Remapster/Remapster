import numpy as np, re, sys
from PIL import Image
from shapely.geometry import Polygon, LineString, Point, box, MultiPolygon
from shapely.ops import unary_union, split, linemerge
im=np.array(Image.open('heightmap.caves.webp')); a=im[...,3]>127
# rows of pixels -> polygon, px
bx=[]
for y in np.where(a.any(1))[0]:
    d=np.diff(np.concatenate([[0],a[y].astype(int),[0]])); s=np.where(d==1)[0]; e=np.where(d==-1)[0]
    bx+= [box(p/2,y/2,q/2,(y+1)/2) for p,q in zip(s,e)]
land=unary_union(bx)
P=Polygon
add=[box(800,1021,870,1027).intersection(P([(807,1020),(857,1020),(857,1028),(806,1028)])),P([(1062,1021),(1112,1021),(1112,1027),(1062,1027)]),
 box(1022,1062,1026,1170), P([(729,1037),(742,1037),(742,1067),(729,1067)]),
 box(728,800,736,810).intersection(box(0,0,1,1)),
 P([(624,983),(632,983),(625,992)]),P([(713,983),(720,983),(722,992)]),
 P([(966,1166),(980,1166),(976,1174),(966,1172)]),
 P([(1002,1166),(1026,1166),(1024,1176),(1004,1178)]),
 P([(1036,1187),(1040,1192),(1043,1200),(1043,1207),(1040,1212),(1036,1208)])]
sub=[P([(960,990),(996,990),(996,1003),(987,1008),(981,1017),(979,1026),(960,1026)])]
land=unary_union([land]+add).difference(unary_union(sub))
land=land.buffer(1.2).buffer(-1.9).buffer(.7).difference(box(1278.5,1465,1281.5,1530))
if land.geom_type!='Polygon':
    gs=sorted(land.geoms,key=lambda g:-g.area); print('pieces',[(round(g.area),[round(v) for v in g.bounds]) for g in gs]); land=MultiPolygon([g for g in gs if g.area>300])
gs=list(land.geoms) if land.geom_type=='MultiPolygon' else [land]
def rnd(g):
    f=lambda r:[(round(x),round(y)) for x,y in r.coords]
    return P(f(g.exterior),[f(r) for r in g.interiors if P(r).area>60])
EX={'z7k4':box(700,700,824,815),'z7k2':box(1544,700,1700,800),'z7k0':box(1425,1100,1520,1204),'z7k6':box(1425,440,1520,500)}
gs2=[]; north=None
for g in gs:
    s=rnd(g.simplify(1.3)); assert s.is_valid,s.bounds
    if s.intersects(EX['z7k6']): north=s.intersection(EX['z7k6'])
    for b in EX.values(): s=s.difference(b)
    s=rnd(s) if s.geom_type=='Polygon' else rnd(max(s.geoms,key=lambda q:q.area))
    gs2.append(s)
print('holes',[(round(P(r).area),[round(v) for v in P(r).bounds]) for g in gs2 for r in g.interiors])
# cuts: kind, area, id, points
T096=[(591,1240),(596,1237),(603,1242),(611,1247),(618,1247),(624,1243)]
C=[('shore','lower-caves',[(1054,1483),(1045,1480),(1038,1482),(1034,1487),(1033,1492),(1035,1498)]),
('shore','middle-caves',[(1189,1158),(1198,1157),(1204,1161),(1207,1168),(1204,1176)]),
('shore','lower-caves',[(1243,1478),(1236,1478),(1230,1483),(1228,1489),(1231,1497)]),
('shore','lower-caves',[(1317,1478),(1324,1478),(1330,1483),(1332,1489),(1329,1497)]),
('shore','western-halls',[(850,1116),(845,1120),(843,1127),(846,1134),(852,1138),(858,1138)]),
('shore','lower-caves',[(804,1506),(811,1501),(827,1499),(840,1494),(849,1495),(856,1502),(863,1508)]),
('shore','stream-hall',[(980,1059),(982,1080),(984,1097),(982,1116),(981,1136),(983,1152),(981,1168)]),
('shore','stream-hall',[(1013,1060),(1015,1071),(1010,1084),(1011,1114),(1008,1136),(1006,1152),(1007,1168)]),
('ledge','stream-hall',[(968,1168),(981,1168),(988,1172),(1002,1173),(1007,1168),(1015,1168),(1024,1173)]),
('shore','lower-caves',[(975,1184),(981,1192),(990,1197),(1000,1198),(1007,1196),(1011,1192)]),
('ledge','western-halls',[(731,1037),(735,1043),(733,1052),(731,1060),(733,1068)]),
('ledge','western-halls',T096),
('seam','',[(1240,770),(1256,770)]),('seam','',[(921,950),(937,950)]),('seam','',[(920,1200),(938,1200)]),
('seam','',[(1036,1044),(1058,1068)]),('seam','',[(1238,1212),(1256,1212)])]
rings=[]
for g in gs2:
    for r in [g.exterior,*g.interiors]: rings.append([tuple(map(int,p)) for p in r.coords[:-1]])
nodes=set(); lines=[]
def attach(p):
    best=None
    for ri,r in enumerate(rings):
        for i in range(len(r)):
            s=LineString([r[i],r[(i+1)%len(r)]]); d=s.distance(Point(p))
            if best is None or d<best[0]: best=(d,ri,i,s)
    d,ri,i,s=best
    if d>9: print('FAR',p,round(d,1))
    q=s.interpolate(s.project(Point(p))); q=(round(q.x),round(q.y)); r=rings[ri]
    for v in (r[i],r[(i+1)%len(r)]):
        if abs(v[0]-q[0])+abs(v[1]-q[1])<=3: q=v; break
    else: r.insert(i+1,q)
    nodes.add(q); return q
for k,ar,pts in C:
    pts=list(pts)
    if not(k=='shore' and ar=='stream-hall'): pts[0]=attach(pts[0]); pts[-1]=attach(pts[-1])
    else: pts[0]=attach(pts[0])
    lines.append((k,ar,pts))
# faces
from shapely.ops import polygonize
segs=[LineString([r[i],r[(i+1)%len(r)]]) for r in rings for i in range(len(r))]+[LineString(p) for _,_,p in lines]
faces=list(polygonize(unary_union(segs)))
outer=unary_union([P(r) for r in rings if P(r).area>20000][:9])
solid=[]
WATER=[(1050,1508),(1176,1180),(1256,1500),(1304,1500),(870,1116),(832,1540),(996,1100),(990,1180)]
SEED={'north-caves':(1290,630),'marjami-caves':(832,980),'western-halls':[(670,920),(780,1190),(608,1270)],'stream-hall':[(955,1110),(1030,1110)],'middle-caves':(1020,880),'lower-caves':(1020,1330)}
landU=MultiPolygon([]) 
exts=[P(g.exterior) for g in gs2]; 
def island(f):
    p=f.representative_point(); return not any(g.buffer(1).contains(p) for g in gs2)
def d(p,close=False): return 'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in p)+(' Z' if close else '')
def fd(f): return ' '.join(d(list(r.coords)[:-1],True) for r in [f.exterior,*f.interiors])
floors=[]
for f in faces:
    if island(f): continue
    if any(f.contains(Point(w)) for w in WATER): continue
    ar=[k for k,v in SEED.items() for s in (v if isinstance(v,list) else [v]) if f.contains(Point(s))]
    if not ar: print('unnamed face',round(f.area),f.bounds)
    floors.append((ar[0] if ar else 'lower-caves',f))
atop=[]
def area_of(l):
    m=l.interpolate(.5,normalized=True)
    if any(m.distance(P(w)) <0 for w in []): pass
    b=min(floors,key=lambda t:(-t[1].boundary.intersection(l).length, t[1].distance(m)))
    return b[0]
# walls: rings broken at nodes and at exits
def isexit(p,q):
    return any((p[0]==q[0]==v and lo<=min(p[1],q[1]) and max(p[1],q[1])<=hi) for v,lo,hi in((824,770,815),(1544,715,750))) or any((p[1]==q[1]==v and lo<=min(p[0],q[0]) and max(p[0],q[0])<=hi) for v,lo,hi in((1204,1425,1460),(500,1425,1460)))
walls=[]; ends={}
for r in rings:
    n=len(r); st=next((i for i in range(n) if isexit(r[i-1],r[i])),None)
    if st is None: st=next((i for i in range(n) if r[i] in nodes),0)
    r=r[st:]+r[:st]; cur=[r[0]]
    for i in range(1,n+1):
        p,q=r[i-1],r[i%n]
        if isexit(p,q):
            ends[(p,q)]=1
            if len(cur)>1: walls.append(cur)
            cur=[q]; continue
        cur.append(q)
        if q in nodes and i<n: walls.append(cur); cur=[q]
    if len(cur)>1: walls.append(cur)
print('exits',list(ends))
out={k:[] for k in SEED}; n=[0,0,0]
for ar,f in floors:
    n[0]+=1; out[ar].append(f'<path id="floor-{n[0]}" data-layer="floor-L0" class="rm-f-floor_field" d="{fd(f)}"/>')
CTX=[('marjami-caves',{824},[(807,784),(795,781),(784,774),(774,786),(787,796),(805,800)],'x'),
('north-caves',{1544},[(1557,730),(1568,737),(1575,749),(1576,762),(1575,780),(1558,780),(1559,766),(1557,753),(1551,744)],'x'),
('middle-caves',{1204},[(1437,1192),(1443,1180),(1454,1172),(1468,1171),(1484,1172),(1484,1189),(1469,1188),(1459,1190),(1453,1197)],'y')]
for ar,v,pts,ax in CTX:
    e=[k for k in ends if (k[0][0] if ax=='x' else k[0][1]) in v and k[0][0 if ax=='x' else 1]==k[1][0 if ax=='x' else 1]][0]
    e=sorted(e,key=lambda p:p[1] if ax=='x' else p[0])
    if ax=='x' : ring=[e[0]]+pts+[e[1]]
    else: ring=[e[0]]+pts+[e[1]]
    assert P(ring).is_valid
    n[0]+=1; out[ar].append(f'<path id="floor-{n[0]}" data-layer="context" class="rm-f-floor_field" d="{d(ring,True)}"/>')
n[0]+=1; north=max(north.geoms,key=lambda g:g.area) if hasattr(north,'geoms') else north
out['north-caves'].append(f'<path id="floor-{n[0]}" data-layer="context" class="rm-f-floor_field" d="{fd(rnd(north))}"/>')
for k,ar,p in lines:
    if k=='seam': continue
    if k=='shore': n[1]+=1; out[ar].append(f'<path id="wall-{100+n[1]}" data-layer="walls" class="rm-s-water_edge" d="{d(p)}"/>')
    else:
        n[2]+=1; i='ledge-t096fe' if abs(p[0][0]-591)<9 else f'ledge-{n[2]}'
        out[ar].append(f'<path id="{i}" data-layer="walls" class="rm-s-wall" d="{d(p)}"/>')
T={m[1]:LineString([tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',m[2])]).buffer(6) for m in re.finditer(r'id="(wall-t\w+)"[^>]*? d="([^"]+)"',open('walls.svg').read())}
own=[]
for w in walls:
    L=LineString(w); b=max(T,key=lambda t:T[t].intersection(L).length); own.append(b if T[b].intersection(L).length>.4*L.length else None)
seen={}
for i,w in enumerate(walls,1):
    wid=f'wall-{i}'; t=own[i-1]
    if t: seen[t]=seen.get(t,0)+1; wid=t if own.count(t)==1 else f'{t}.{seen[t]}'
    c=w[0]==w[-1]; out[area_of(LineString(w))].append(f'<path id="{wid}" data-layer="walls" class="rm-s-wall" d="{d(w[:-1] if c else w,c)}"/>')
NAME={'north-caves':'North Caves','marjami-caves':'Caves at Marjami Ravine','western-halls':'Western Halls','stream-hall':'Stream Hall','middle-caves':'Middle Caves','lower-caves':'Lower Caves'}
s=open('drawing.svg').read(); body=''.join(f'<g id="{k}" data-name="{NAME[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in out.items())
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))
print(len(walls),'walls',sum(map(len,walls)),'points',len(floors),'floors')

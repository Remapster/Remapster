# r0 only: later rounds edit out/drawing.svg directly (scratch/r1.py). Running this again would undo them.
import json,re,math
import numpy as np
from PIL import Image
from shapely.geometry import shape,Polygon,LineString,Point,box,MultiLineString
from shapely.ops import unary_union,linemerge
from shapely import affinity, contains_xy
src=open('drawing.svg').read()
W=json.load(open('walkable.geojson'))
main=[f for f in W['features'] if f['properties']['piece']==0][0]['geometry']['coordinates']
holes=[Polygon(r) for r in main[1:]]
outer=Polygon(main[0]).buffer(0)
# cliff tops of the north-west headland: out by hand
top=Polygon([(586,713),(603,713),(612,720),(620,731),(630,742),(645,752),(660,765),(668,777),(684,777),(700,775),(708,780),(716,790),(722,792),(722,800),(716,816),(703,822),(698,832),(690,848),(672,856),(655,857),(640,850),(640,790),(586,735)])
bridgeN=box(400,690,528,716); bridgeS=Polygon([(400,1000),(592,892),(598,880),(590,866),(400,950)])
cave=box(1575,1279,1610,1345)
tun=[box(960,1351,985,1400),box(1255,1322,1280,1370)]
f=outer
for q in [top,bridgeN,bridgeS,cave]+tun: f=f.difference(q)
keep=f.intersection(unary_union([box(1425,1370,1500,1515),box(596,680,650,745),box(845,890,905,940),box(1505,1250,1575,1300)]))
f=f.buffer(3.5).buffer(-7).buffer(3.5)
print([[round(v) for v in g.bounds] for g in (f.geoms if hasattr(f,'geoms') else [f])])
f=f.union(keep.buffer(1.5).buffer(-2.5).buffer(1.5)).buffer(.5)
if f.geom_type!='Polygon': f=max(f.geoms,key=lambda g:g.area)
f=Polygon(f.exterior)
mount=[holes[i-1].buffer(3).buffer(-3) for i in (1,7,15)]
def poly(g,t=1.3):
    g=g.simplify(t); g=Polygon([(round(x),round(y)) for x,y in g.exterior.coords])
    return g if g.is_valid else max(g.buffer(0).geoms,key=lambda a:a.area)
f=poly(f); mount=[poly(m) for m in mount]
zoneN=box(500,630,592,780)
zoneS=Polygon([(560,825),(622,825),(668,848),(676,878),(660,935),(560,935)])
zoneM=box(1400,1430,1510,1540)
inner=f
for z in (zoneM,): inner=inner.difference(z)
if inner.geom_type!='Polygon': inner=max(inner.geoms,key=lambda a:a.area)
ctx=[f.intersection(zoneN),f.intersection(zoneS),f.intersection(zoneM)]
print('ctx',[c.bounds for c in ctx])
ctx=[max(c.geoms,key=lambda a:a.area) if hasattr(c,'geoms') else c for c in ctx]
bn=Polygon([(448,700),(532,700),(532,708),(448,708)])
bs=Polygon([(422,970),(596,869),(600,875),(426,976)])
ctx[0]=bn.difference(inner.buffer(-1)); ctx[1]=bs.difference(inner.buffer(-1))
els=[]
n=[0]
def d(cs,close=False):
    p=[]
    for x,y in cs:
        q=(round(x),round(y))
        if not p or p[-1]!=q:p.append(q)
    if close and p[0]==p[-1]:p=p[:-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if close else '')
G={}
def add(area,layer,cls,dd,id=None,extra=''):
    n[0]+=1
    pre={'floor-L0':'floor','context':'floor','walls':'wall'}[layer]
    id=id or f'{pre}-{n[0]}'
    G.setdefault(area,[]).append(f'<path id="{id}" class="{cls}" data-layer="{layer}" {extra}d="{dd}"/>')
def lines(g):
    if g.is_empty:return []
    if g.geom_type=='LineString':return [g]
    if g.geom_type in('MultiLineString','GeometryCollection'):
        L=[x for x in g.geoms if x.geom_type=='LineString']
        if not L: return []
        m=linemerge(MultiLineString(L)); return [m] if m.geom_type=='LineString' else list(m.geoms)
    return []
towers=[]
for i in (5,6,9,11,12,14):
    c=holes[i-1].centroid
    r=6.5
    towers.append(Polygon([(round(c.x+r*math.cos(math.radians(a))),round(c.y+r*math.sin(math.radians(a)))) for a in range(0,360,60)]))
fl='M'
rings=[inner.exterior]+[m.exterior for m in mount]+[t.exterior for t in towers]
add('field','floor-L0','rm-f-floor_field',' '.join(d(r.coords,True) for r in rings),extra='fill-rule="evenodd" ')
names=['to-port-jeuno','to-rolanberry-fields','to-meriphataud-mountains']

for a,c in zip(names,ctx): add(a,'context','rm-f-floor_field' if 'mer' in a else 'rm-f-floor_built',d(c.exterior.coords,True))
for a,x,y0,y1 in (('garlaige-west',973,1348,1400),('garlaige-east',1267,1318,1370)):
    # start inside the field edge
    add(a,'context','rm-f-floor_built',d(box(x-3,y0,x+3,y1).exterior.coords,True),extra='data-covered="yes" ')
gaps=[bn,bs,box(530,630,549,641.5),box(531,766.5,548,775),box(593,825,616,833.5),box(627,926.5,645,935),zoneM.buffer(.6),box(969.5,1340,976.5,1362),box(1263.5,1310,1270.5,1335)]
cm=box(1572.5,1280.5,1580,1286.5)
per=LineString(inner.exterior.coords)
for q in gaps+[cm]: per=per.difference(q)
for l in lines(per): add('field','walls','rm-s-wall',d(l.coords))
for m,a in zip(mount,('rock-l7','gausebit-mountains','rock-g6')): add(a,'walls','rm-s-wall',d(m.exterior.coords,True))
for t in towers: add('towers','walls','rm-s-wall_built',d(t.exterior.coords,True))
# forts
forts=[holes[i-1] for i in (2,3,4,8,10,31,34,23,69,72,75,89,93,97,100,108,115,126,137)]+[holes[52].union(holes[57])]
fp=[]
for h in forts:
    R=h.minimum_rotated_rectangle
    c=list(R.exterior.coords); best=None
    ctr=R.centroid
    for k in range(4):
        a,b=c[k],c[k+1]; mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        ux,uy=mx-ctr.x,my-ctr.y;L=math.hypot(ux,uy);ux/=L;uy/=L
        s=LineString([(ctr.x+ux*7,ctr.y+uy*7),(mx,my)]).buffer(1.5).intersection(h).area
        if best is None or s<best[0]: best=(s,ux,uy)
    _,ux,uy=best; vx,vy=-uy,ux
    # bounds in the fort's own axes
    P=np.array(h.convex_hull.exterior.coords)-[ctr.x,ctr.y]
    u=P@[ux,uy];v=P@[vx,vy]
    t=1.6; u0=u.min()+t;v0=v.min()+t;v1=v.max()-t;ue=u.max(); uf=ue-6
    vm=(v0+v1)/2
    W_=lambda a,b:(ctr.x+a*ux+b*vx,ctr.y+a*uy+b*vy)
    p=min(((i,j) for i in range(-5,6) for j in range(-5,6) if 4.4<=math.hypot(i,j)<=5.15),key=lambda k:-(k[0]*ux+k[1]*uy)/math.hypot(*k)); q=(-p[1],p[0]); m=W_(ue-.5,vm); m=(round(m[0]),round(m[1]))
    e1=(m[0]-q[0],m[1]-q[1]); e2=(m[0]+q[0],m[1]+q[1])
    b1=(e1[0]-p[0],e1[1]-p[1]); b2=(e2[0]-p[0],e2[1]-p[1]); uf=ue-.5-math.hypot(*p)
    pts=[e1,b1,W_(uf,v0),W_(u0,v0),W_(u0,v1),W_(uf,v1),b2,e2]
    print('fort',round(ctr.x),round(ctr.y),'gate',round(best[1],2),round(best[2],2),'cover',round(best[0],1))
    fp.append(Polygon(pts)); add('forts','walls','rm-s-wall_built',d(pts))
# free-standing walls
free=[]
for i in (22,27,28,33,39,41,44,112,120,123):
    h=holes[i-1]
    # longest chord direction, through the thin side: densest line
    P=np.array(h.convex_hull.exterior.coords); best=None
    bx=[(p,q) for p in P for q in P if tuple(p)<tuple(q)]
    p,q=max(bx,key=lambda s:LineString(s).buffer(.8).intersection(h).area*1+LineString(s).length*.2)
    free.append(LineString([p,q])); add('old-walls','walls','rm-s-wall_built',d([p,q]))
add('ramparts','walls','rm-s-wall_built',d([(682,723),(700,742),(700,748)]))
add('ramparts','walls','rm-s-wall_built',d([(700,757),(700,762),(684,776)]))
add('ramparts','walls','rm-s-wall_built',d([(710,826),(720,837)]))
add('ramparts','walls','rm-s-wall_built',d([(731,855),(740,869)]))
ramp=[LineString([(682,720),(701,742),(701,762),(682,778)]),LineString([(702,816),(740,869)])]
# ledges from the traced lines
crys=[LineString([(1098,1130),(1108,1160),(1122,1195),(1142,1228),(1154,1262),(1158,1296)]),LineString([(852,834),(885,868),(908,884),(940,926)]),LineString([(962,954),(976,978)])]
avoid=unary_union([p.buffer(3) for p in fp]+[t.buffer(4) for t in towers]+[l.buffer(4) for l in free+ramp]+[c.buffer(8) for c in crys]+[box(1000,1266,1030,1282),box(524,694,542,714),box(1364,726,1384,740)])
allow=Polygon(inner.exterior,[m.exterior for m in mount]).buffer(-4.5)
tr=[]
for m in re.finditer(r'<path id="(wall-t\w+)"[^>]*? d="([^"]+)"',open('walls.svg').read()):
    pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    if len(pts)<2: continue
    L=LineString(pts); 
    if L.intersection(allow).length<4: continue
    for l in lines(L.intersection(allow).difference(avoid)):
        if l.length>=5: tr.append([m[1],list(l.coords)])
# join ends that nearly meet
while True:
    best=None
    for i in range(len(tr)):
        for j in range(i+1,len(tr)):
            for a in (0,-1):
                for b in (0,-1):
                    s=math.dist(tr[i][1][a],tr[j][1][b])
                    if s<=11 and (best is None or s<best[0]): best=(s,i,j,a,b)
    if not best: break
    s,i,j,a,b=best
    A=tr[i][1] if a==-1 else tr[i][1][::-1]; B=tr[j][1] if b==0 else tr[j][1][::-1]
    k=max((tr[i],tr[j]),key=lambda t:LineString(t[1]).length)[0]
    tr=[t for q,t in enumerate(tr) if q not in(i,j)]+[[k,A+B]]
seen=set()
for id,c in tr:
    l=LineString(c).simplify(1.2)
    if l.length<14: print('short',id,[round(v) for v in l.bounds]);continue
    nid='ledge-'+id[5:]
    if nid in seen: nid+='b'
    seen.add(nid)
    c=list(l.coords)
    for e in (0,-1):
        p=Point(c[e]); B=unary_union([inner.exterior]+[m.exterior for m in mount])
        if p.distance(B)<9:
            q=B.interpolate(B.project(p)) if B.geom_type=='LineString' else min((g.interpolate(g.project(p)) for g in [inner.exterior]+[m.exterior for m in mount]),key=lambda q:q.distance(p))
            c=[(q.x,q.y)]+c if e==0 else c+[(q.x,q.y)]
    add('terraces','walls','rm-s-wall',d(c),id=nid)
# side cave
cv=[holes and Polygon(main[0]).buffer(0).intersection(cave)][0]
cv=max(cv.geoms,key=lambda a:a.area) if hasattr(cv,'geoms') else cv
cv=poly(cv.buffer(1.5).buffer(-1.5),.8)
add('side-cave','floor-L0','rm-f-paper',d(cv.union(box(1574,1281,1577,1286)).buffer(0).exterior.coords,True))
for l in lines(LineString(cv.exterior.coords).difference(box(1560,1270,1577,1292))): add('side-cave','walls','rm-s-trail',d(l.coords))
# coast, from the game map, on the data where it has ground
C=json.load(open('scratch/coast.json'))
for c in C: 
    for l in lines(LineString(c).difference(bn.buffer(1)).difference(bs.buffer(1))): add('coast','walls','rm-s-wall',d(l.coords))
json.dump([list(ctx[0].exterior.coords),list(ctx[1].exterior.coords)],open('scratch/ctx.json','w'))
nm={'field':'Sauromugue Champaign','gausebit-mountains':'Gausebit Mountains'}
out=''.join(f'<g id="{a}" data-name="{nm.get(a,a.replace("-"," ").capitalize())}">\n'+'\n'.join(e)+'\n</g>\n' for a,e in sorted(G.items(),key=lambda x:['field','terraces'].index(x[0]) if x[0] in('field','terraces') else 9))
open('out/drawing.svg','w').write(src.replace('</svg>',out+'</svg>'))
print({a:len(e) for a,e in G.items()})

import sys,json,re,math,numpy as np
sys.path.insert(0,'.')
import measure
from collections import defaultdict
from shapely.geometry import *
from shapely.geometry import shape
from shapely.ops import unary_union,linemerge,nearest_points
from scipy import ndimage as nd
HUTS=[(892,1357,10),(1238,1256,11),(1297,1442,11),(1391,1441,11),(862,1455,10)]
walk=unary_union([shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']])
# ground under the cliffs, from the heights
U0,V0,U1,V1=640,384,1480,1850
h=measure.heights('ground',U0,V0,U1,V1)[0]
m=np.nan_to_num(h,nan=99)<4.8
lab,_n=nd.label(~m); sz=np.bincount(lab.ravel()); m=m|((sz[lab]<2400)&(lab>0))
polys=[]
for r in range(m.shape[0]):
    d=np.flatnonzero(np.diff(np.concatenate([[0],m[r].astype(int),[0]])))
    for x0,x1 in zip(d[::2],d[1::2]): polys.append(box(U0+x0/2,V0+r/2,U0+x1/2,V0+r/2+.5))
low=unary_union(polys)
P=unary_union([walk.buffer(.3),low])
P=P.buffer(4).buffer(-4)
P=max(P.buffer(-3.2).geoms,key=lambda g:g.area).buffer(3.2) if P.buffer(-3.2).geom_type=='MultiPolygon' and 0 else P.buffer(-3.2).buffer(3.2)
gs=[g for g in (P.geoms if P.geom_type=='MultiPolygon' else [P]) if g.intersects(walk) and g.area>1500]
print('pieces',[(round(g.area),[round(v) for v in g.bounds],[round(Polygon(i).area) for i in g.interiors]) for g in gs])
def ri(g): return [(round(x),round(y)) for x,y in g]
# keep the big inner blocks between the ways as holes, fill the small ones
P=unary_union([Polygon(g.exterior,[i for i in g.interiors if Polygon(i).area>1200]) for g in gs])
P=P.simplify(1.7)
def rnd(g):
    out=[]
    for q in (g.geoms if hasattr(g,'geoms') else [g]):
        if q.geom_type!='Polygon' or q.area<20: continue
        q=Polygon(ri(q.exterior.coords),[ri(i.coords) for i in q.interiors])
        out.append(q if q.is_valid else q.buffer(0))
    return unary_union(out)
P=rnd(P)
def sq(x,y):
    if x<=772 and 1040<y<1070: return (768,1049 if y<1056 else 1065)
    if x>=1212 and 978<y<1006: return (1216,985 if y<992 else 1001)
    return (x,y)
P=Polygon([sq(*p) for p in P.exterior.coords],[[sq(*p) for p in i.coords] for i in P.interiors]).buffer(0)
ctx={'north-exit':box(900,370,978,430),'balga-exit':box(815,1545,864,1592),'middle-passage':box(975,1020,1006,1056)}
drop=[box(970,370,1020,430).difference(ctx['north-exit']),box(770,1540,815,1660)]
C={k:rnd(P.intersection(b)) for k,b in ctx.items()}
F=P.difference(unary_union(list(ctx.values())+drop))
W=unary_union([box(740,876,1012,1180),box(850,867,880,877),box(858,1175,944,1184)])
E=unary_union([box(1012,876,1240,1180),box(1040,867,1068,877),box(1170,1175,1194,1184)])
tun=unary_union([W,E])
rock=Polygon([(912,1312),(906,1316),(904,1326),(911,1336),(922,1341),(933,1339),(940,1334),(929,1330),(921,1322)])
pit=Polygon([(912,1312),(913,1302),(917,1292),(924,1290),(933,1294),(938,1304),(946,1313),(950,1323),(948,1330),(940,1334),(929,1330),(921,1322)])
floors={}
for k,g in {'west-tunnels':F.intersection(W),'east-tunnels':F.intersection(E),'north-canyon':F.difference(tun).intersection(box(0,0,2048,1000)),'south-canyon':F.difference(tun).intersection(box(0,1000,2048,2048))}.items():
    floors[k]=rnd(g)
    if floors[k].geom_type!='Polygon':
        print(k,'bits',[(round(q.area),[round(v) for v in q.bounds]) for q in floors[k].geoms]); _q=[q for q in floors[k].geoms if q.area>1000]; floors[k]=_q[0] if len(_q)==1 else MultiPolygon(_q)
    print(k,round(g.area),floors[k].geom_type,[round(v) for v in g.bounds])
T=unary_union(list(floors.values())).buffer(.05).buffer(-.05)
# traced lines worth naming
wd=re.findall(r'<path id="(wall-t\w+)"[^>]*?data-trace="ground"[^>]*? d="([^"]+)"',open('walls.svg').read())
tr={}
for i,d in wd:
    pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',d)]
    if len(pts)>1 and T.buffer(10).contains(LineString(pts)) : tr[i]=LineString(pts)
print(len(tr),'traced near')
used={}
pieces=[]
def parts(g): return list(g.geoms) if hasattr(g,'geoms') else [g]
op=unary_union([c.buffer(.05) for c in C.values()]+[box(760,1040,768.05,1070),box(1215.95,975,1230,1010)])
for area,fl in floors.items():
    cls='rm-s-detail' if 'tunnel' in area else 'rm-s-wall'
    other=unary_union([o for k,o in floors.items() if k!=area]).buffer(.05)
    b=fl.boundary.difference(unary_union([op,other]))
    b=linemerge(b) if hasattr(b,'geoms') else b
    for ln in parts(b):
        pts=ri(ln.coords); pts=[p for n,p in enumerate(pts) if n==0 or p!=pts[n-1]]
        if len(pts)<2: continue
        ids=[]
        for a,c in zip(pts,pts[1:]):
            mid=LineString([a,c]); best=min(tr,key=lambda i:max(tr[i].distance(Point(a)),tr[i].distance(Point(c))))
            dd=max(tr[best].distance(Point(a)),tr[best].distance(Point(c)))
            ids.append(best if dd<7 else None)
        # runs, short ones join the run before
        runs=[]
        for n,i in enumerate(ids):
            L=LineString(pts[n:n+2]).length
            if runs and (runs[-1][0]==i or i is None): runs[-1][2]=n+1; runs[-1][3]+=L
            else: runs.append([i,n,n+1,L])
        ch=True
        while ch and len(runs)>1:
            ch=False
            for q in range(len(runs)):
                if runs[q][3]<100:
                    if q: runs[q-1][2]=runs[q][2]; runs[q-1][3]+=runs[q][3]
                    else: runs[1][1]=runs[0][1]; runs[1][3]+=runs[0][3]
                    runs.pop(q); ch=True; break
            for q in range(len(runs)-1):
                if runs[q][0]==runs[q+1][0]: runs[q][2]=runs[q+1][2]; runs[q][3]+=runs[q+1][3]; runs.pop(q+1); ch=True; break
        for i,s,e,L in runs: pieces.append([area,cls,i,pts[s:e+1],L])
best={}
for n,p in enumerate(pieces):
    if p[2] and (p[2] not in best or p[4]>pieces[best[p[2]]][4]): best[p[2]]=n
G=defaultdict(list); nw=1; nl=1; nf=1
def dp(r,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in r)+(' Z' if close else '')
def poly(g):
    s=[]
    for q in parts(g):
        for r in [q.exterior]+list(q.interiors): s.append(dp(ri(r.coords)[:-1],True))
    return ' '.join(s)
def fl(area,g,layer,cls):
    global nf
    G[area].append(f'<path id="floor-{nf}" class="{cls}" data-layer="{layer}" fill-rule="evenodd" d="{poly(g)}"/>'); nf+=1
def wl(area,pts,cls='rm-s-wall',id=None,layer='walls',close=False,kind='wall'):
    global nw,nl
    if not id:
        if kind=='wall': id=f'wall-{nw}'; nw+=1
        else: id=f'ledge-{nl}'; nl+=1
    G[area].append(f'<path id="{id}" class="{cls}" data-layer="{layer}" d="{dp(pts,close)}"/>')
from shapely.ops import split
shores=[]
allv=lambda g:[c for r in [g.exterior]+list(g.interiors) for c in r.coords]
for dx,dy in ((0,0),(768,64)):
    v=allv(floors['south-canyon']); near=lambda p:tuple(int(k) for k in min(v,key=lambda c:math.dist(c,p)))
    a,z=near((685+dx,1485+dy)),near((688+dx,1511+dy)); print('shore ends',(a[0]-dx,a[1]-dy),(z[0]-dx,z[1]-dy))
    ln=[a]+[(x+dx,y+dy) for x,y in ((678,1488),(676,1496),(678,1503),(683,1510))]+[z]
    q=sorted(split(floors['south-canyon'],LineString(ln)).geoms,key=lambda g:-g.area); print('pond',[round(k.area) for k in q])
    pond_wall=q[0]; shores.append(ln); floors['pond%d'%dx]=q[1]; floors['south-canyon']=q[0]
holes=unary_union([rock,pit])
for a in ['north-canyon','west-tunnels','east-tunnels','south-canyon']:
    g=floors[a]
    if a=='south-canyon': g=g.difference(holes)
    fl(a,g,'floor-L0','rm-f-paper' if 'tunnel' in a else 'rm-f-floor_field')
fl('north-canyon',C['north-exit'],'context','rm-f-floor_field')
fl('south-canyon',C['balga-exit'],'context','rm-f-floor_field')
fl('west-tunnels',C['middle-passage'],'context','rm-f-paper')
def endys(g,x):
    s=g.intersection(LineString([(x,960),(x,1080)])); return ri([(0,s.bounds[1]),(0,s.bounds[3])])
b=floors['west-tunnels'].bounds; ys=[p for _g in parts(floors['west-tunnels']) for p in _g.exterior.coords if p[0]<=b[0]+1]; print('w end',ys)
y0,y1=min(p[1] for p in ys),max(p[1] for p in ys); x=round(b[0]); fl('west-tunnels',Polygon([(x-32,y0),(x,y0),(x,y1),(x-32,y1)]),'context','rm-f-paper')
b=floors['east-tunnels'].bounds; ys=[p for p in floors['east-tunnels'].exterior.coords if p[0]>=b[2]-1]; print('e end',ys)
y0,y1=min(p[1] for p in ys),max(p[1] for p in ys); x=round(b[2]); fl('east-tunnels',Polygon([(x,y0),(x+32,y0),(x+32,y1),(x,y1)]),'context','rm-f-paper')
for n,(a,c,i,pts,L) in enumerate(pieces): wl(a,pts,c,i if i and best[i]==n else None, close=False)
S='south-canyon'
def snap(p):
    q=nearest_points(LineString(max(parts(floors[S]),key=lambda g:g.area).exterior.coords) ,Point(p))[0]
    v=min((Point(c) for r in [floors[S].exterior]+list(floors[S].interiors) for c in r.coords),key=lambda c:c.distance(Point(p)))
    print('snap',p,(v.x,v.y),round(v.distance(Point(p)),1)); return (int(v.x),int(v.y))
A=[snap((909,1184)),(919,1193),(922,1208),(922,1224),(918,1238),(918,1253),(934,1254),(942,1250),(965,1253),(968,1246),(977,1246),(981,1254),(988,1253),(985,1265),(986,1280),(992,1294),(985,1303),(987,1311),snap((998,1317))]
B=[snap((1241,1378)),(1252,1388),(1254,1399),(1251,1410),(1254,1422),(1252,1434),(1254,1450),(1247,1458),(1253,1469),(1254,1490),(1259,1500),snap((1264,1510))]
wl(S,A,kind='ledge'); wl(S,B,kind='ledge')
wl(S,ri(rock.exterior.coords)[:-1],id='wall-t2baf1',close=True)
wl(S,ri(pit.exterior.coords)[:-3],'rm-s-water_edge')
G[S][-1]=G[S][-1]
import math
hid={0:'ledge-t68f9b',1:'ledge-t55590',2:'ledge-t9eb97'}
for n,(x,y,r) in enumerate(HUTS):
    wl(S,[(round(x+r*math.cos(math.radians(a+22.5))),round(y+r*math.sin(math.radians(a+22.5)))) for a in range(0,360,45)],id=hid.get(n),close=True,kind='ledge')
wl(S,[(1067,1753),(1079,1753),(1079,1765),(1067,1765)],'rm-s-wall_built',id='wall-t246c2',close=True)
for q in shores: wl(S,q,'rm-s-water_edge')
br=[(815,1298),(815,1276),(873,1276),(873,1266),(884,1266),(884,1288),(825,1288),(825,1298)]
fl(S,Polygon(br),'floor-L1','rm-f-floor_built')
wl(S,br[:4],'rm-s-wall_built',id='wall-tead3a'); wl(S,br[4:],'rm-s-wall_built',id='wall-tad0e0')
for xs in ((838,841),(858,860)):
    a,b_=xs if xs[0]==838 else (858,860)
    top=snap((a,1248)); bot=snap((a,1312))
    wl(S,[top,(a,1257),(b_,1270),(b_,1276)],'rm-s-water_edge'); wl(S,[(b_,1276),(b_,1288)],'rm-s-water_edge',layer='walls-hidden'); wl(S,[(b_,1288),(a,1304),bot],'rm-s-water_edge')
src=open('drawing.svg').read(); head=src[:src.index('</defs>')+7]
names={'north-canyon':'North Canyon','west-tunnels':'West Tunnels','east-tunnels':'East Tunnels','south-canyon':'South Canyon'}
open('out/drawing.svg','w').write(head+'\n'+'\n'.join(f'<g id="{k}" data-name="{names[k]}">\n'+'\n'.join(G[k])+'\n</g>' for k in names)+'\n</svg>\n')
print('walls',len(pieces),'traced ids',len(best))

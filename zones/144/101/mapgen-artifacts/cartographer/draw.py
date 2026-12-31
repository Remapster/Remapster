import sys; sys.path.insert(0,'scratch')
from build import *
from shapely.geometry.polygon import orient
from shapely.geometry import MultiPolygon
G=lambda g:[x for x in (g.geoms if hasattr(g,'geoms') else [g]) if not x.is_empty]
import re
tr={m[0]:m[1] for m in re.findall(r'id="(wall-t\w+)"[^>]* d="([^"]+)"',open('walls.svg').read())}
P=lambda d:[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)]
# platform rim: radius of the crest, evened out, pillars and statue passed over
rr={}
for a,r,_ in rim: rr[a]=float(np.clip(r,199,209))
ks=sorted(rr); sm=[.35*np.median([rr[ks[(i+k)%len(ks)]] for k in(-1,0,1)])+.65*rr[ks[i]] for i in range(len(ks))]
pts=[]
for a,r in zip(ks,sm):
    if a<9 or a>351 or 163<a<197: continue
    th=np.radians(a); pts.append((round(C[0]+r*np.cos(th)),round(C[1]+r*np.sin(th))))
NW,SW=(1133,979),(1133,1076)
half=[p for p in pts if p[1]>C[1]]; up=[p for p in pts if p[1]<C[1]]
rimS=[(1532,1052)]+half+[SW]; rimN=[NW]+up+[(1532,1004)]
wpS,wpN=(985,1076),(985,979)
mouth=[(1012,1076),(1012,1060),(1026,1042),(1026,1024),(1012,1006),(1012,979)]
niche=[(1553,1052),(1553,1004)]
built=Polygon(niche[::-1]+rimS+mouth+rimN)
plat=Polygon(niche[::-1]+rimS+[wpS,wpN]+rimN)
assert built.is_valid and plat.is_valid,(built.is_valid)
pocket=Polygon([(1256,1277),(1280,1268),(1289,1272),(1289,1297),(1277,1303),(1264,1298),(1254,1288)])
# rocks
dark=(L<78)&al
yy,xx=np.mgrid[0:S,0:S]
star=[P(tr[i]) for i in('wall-t73fc8','wall-t810ae','wall-t89f4b','wall-t58e10','wall-td1f04')]
star.append([(round(x),round(y)) for x,y in Polygon(P(tr['wall-t57a3d'])).buffer(1.5,join_style=2).exterior.coords])
star+=[[(1288,1255),(1307,1265),(1329,1255),(1323,1280),(1327,1302),(1308,1294),(1289,1303),(1293,1279)]]
from PIL import ImageDraw
d=Image.new('L',(S,S));D=ImageDraw.Draw(d)
for s in star: D.polygon(s,fill=1)
sm_=np.array(d)>0; m=dark|sm_
m&=~((xx-C[0])**2+(yy-C[1])**2<215**2); m&=~((xx>984)&(xx<1180)&(yy>970)&(yy<1082)); m&=~(((abs(xx-1106)<14)|(abs(xx-1048)<8))&(yy>966)&(yy<1100)); m&=~((abs(xx-1106)<14)&(yy>950)&(yy<1100))
m&=~((xx>1500)&(xx<1640)&(yy>990)&(yy<1066)); m[:,:870]=False
m=nd.binary_fill_holes(m); m=nd.binary_opening(m,disk(7))|(sm_&m); m=nd.binary_closing(m,disk(1)); m=nd.binary_fill_holes(m)
g_=Image.new('L',(S,S)); ImageDraw.Draw(g_).polygon([(1254,1276),(1282,1262),(1290,1270),(1290,1300),(1276,1304),(1264,1298),(1254,1288)],fill=1); m&=~(np.array(g_)>0)
rocks=[rnd(p) for p in polys(m,2.4,150)]
R=unary_union(rocks); K=unary_union([plat,cave.exterior.buffer(1)])
R=unary_union([p if p.distance(plat)>9 or (995<p.centroid.x<1060 and p.centroid.y>1080) else p.union(p.union(plat).buffer(6).buffer(-6).difference(plat).intersection(p.buffer(10))) for p in G(R)]).buffer(-1).buffer(1,join_style=2)
# seal the mouth: rock against rock, and rock against the walkway's first pillar
seal=[LineString([(975,972),(985,979)]).buffer(4),LineString([(978,1090),(985,1076)]).buffer(4),LineString([(882,947),(903,945)]).buffer(6),Polygon([(864,1088),(895,1086),(900,1125),(872,1128)]),LineString([(930,955),(938,957)]).buffer(6),LineString([(945,1090),(965,1098)]).buffer(6)]
R=R.union(unary_union(seal))
statue=Polygon([(1553,1004),(1556,998),(1566,995),(1607,1003),(1623,1013),(1623,1043),(1607,1055),(1560,1062),(1553,1052)])
R=R.difference(statue.buffer(5)).difference(plat).intersection(cave)
R=[Polygon(p.exterior).simplify(1.6) for p in G(R) if p.area>150]
lab=np.zeros((S,S),int)
mk=Image.new('L',(S,S));MD=ImageDraw.Draw(mk)
for p in R: MD.polygon([tuple(c) for c in p.exterior.coords],fill=1)
rm_=np.array(mk)>0
sp="""1064,782,38 1138,728,23 1117,807,22 1056,848,17 1101,848,27 1142,875,22 1171,783,29 1168,836,16 1219,838,24 1230,751,27 1002,922,28 1047,945,20 1083,920,27 917,951,20 955,960,26
1328,705,38 1380,716,14 1393,757,30 1280,760,21 1270,803,20 1322,780,24 1436,703,20 1480,731,27 1530,731,26 1490,791,41 1485,843,24 1602,790,43 1530,860,26 1568,845,19 1617,869,28 1583,888,19 1624,918,24 1545,938,25 1570,980,11
1545,1090,14 1547,1126,20 1620,1087,19 1621,1131,26 1584,1153,28 1617,1187,21 1549,1200,41 1470,1213,24 1524,1251,18 1567,1265,20 1600,1250,22 1535,1292,20 1483,1282,31 1441,1270,22 1393,1269,29 1426,1334,37 1353,1307,22 1354,1263,12
1174,1222,25 1142,1245,33 1182,1264,28 1219,1286,26 1254,1326,28 1290,1321,19 1265,1253,23 1308,1278,24 1118,1183,35 1076,1152,22 1077,1200,19 1160,1185,20 1048,1240,30 1216,1246,16 890,1106,20 920,1092,28 969,1106,21 1010,1176,26 1028,1103,20 1100,1117,16 1128,1311,27"""
sp=[tuple(map(int,q.split(','))) for q in sp.split()]
best=np.full((S,S),1e9); lab=np.zeros((S,S),int)
for k,(x,y,rad) in enumerate(sp):
    f=(xx-x)**2+(yy-y)**2-rad*rad; w_=f<best; best[w_]=f[w_]; lab[w_]=k+1
lab[~rm_|(np.array(g_)>0)]=0; n_=len(sp)
cuts=[]
lab=np.unique(lab,return_inverse=True)[1].reshape(lab.shape); n_=lab.max()
objs=nd.find_objects(lab)
for i in range(1,n_+1):
    for j in range(i+1,n_+1):
        a=nd.binary_dilation(lab==i,iterations=1)[objs[i-1][0].start-3:objs[i-1][0].stop+3,objs[i-1][1].start-3:objs[i-1][1].stop+3]
        sub=lab[objs[i-1][0].start-3:objs[i-1][0].stop+3,objs[i-1][1].start-3:objs[i-1][1].stop+3]
        w=np.argwhere(a&(sub==j))
        if len(w)<8: continue
        w=w[:,::-1]+[objs[i-1][1].start-3,objs[i-1][0].start-3]
        far=max(((p,q) for p in w for q in w),key=lambda z:((z[0]-z[1])**2).sum())
        (ax,ay),(bx,by)=far; l=np.hypot(bx-ax,by-ay)
        if l<10: continue
        bd=unary_union([p.exterior for p in R]+[pocket.exterior]); e0,e1=(5/l if bd.distance(Point(q))<4 else 0 for q in((ax,ay),(bx,by))); seg=LineString([(ax-(bx-ax)*e0,ay-(by-ay)*e0),(bx+(bx-ax)*e1,by+(by-ay)*e1)])
        for c in G(seg.intersection(unary_union(R))):
            if c.length>8: cuts.append((c.coords[0],c.coords[-1]))
cuts=[c for c in cuts if LineString(c).distance(Point(899,1105))>6]
pe=[]
bd=unary_union([p.exterior for p in R])
E_=[p for c in cuts for p in c if bd.distance(Point(p))>1.5]
def tie(p):
    if bd.distance(Point(p))<=1.5: return p
    near_=[q for q in E_ if np.hypot(q[0]-p[0],q[1]-p[1])<8]; k=tuple(np.round(np.mean(near_,0)))
    for o in pe:
        if np.hypot(o[0]-k[0],o[1]-k[1])<8: return o
    pe.append(k); return k
cuts=[(tie(a),tie(b)) for a,b in cuts]; cuts=[c for c in cuts if LineString(c).length>6]
print('spikes',n_,'cuts',len(cuts))
solid=unary_union(R+[statue]).difference(pocket)
field=[p for p in G(cave.difference(unary_union([solid,built]+[LineString([a,b]).buffer(.02) for a,b in((wpN,(1012,979)),(wpS,(1012,1076)),((975,970),wpN),((972,1096),wpS),((870,950),(910,945)),((935,955),(945,958)),((860,1105),(905,1105)),((930,1095),(970,1100)))]))) if p.area>120]
reach=[p for p in field if p.intersects(box(500,1000,520,1010))]
ring=[p for p in field if p not in reach]
print('field',[(round(p.area),[round(v) for v in p.bounds]) for p in field],'rocks',len(R))
def co(c,close): 
    q=[]
    for x,y in c:
        k=(round(x),round(y))
        for w in(wpN,wpS):
            if abs(k[0]-w[0])<9 and abs(k[1]-w[1])<8: k=w
        if not q or q[-1]!=k:q.append(k)
    if close and q[0]==q[-1]:q=q[:-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in q)+(' Z' if close else '')
out=[]; pal=' data-unreached="1"'
def line(c,close=False,cls='rm-s-wall',pale=False,layer='walls',id_=None,extra=''):
    out.append((id_,f'class="{cls}" data-layer="{layer}"'+(pal if pale else '')+extra+f' d="{co(c,close)}"'))
def floor(p,cls):
    p=orient(p); out.append(('floor',f'class="{cls}" data-layer="floor-L0" d="'+co(p.exterior.coords,True)+''.join(' '+co(i.coords,True) for i in p.interiors)+'"'))
areas={}
def area(n):
    global out; out=[]; areas[n]=out
area('cave')
for p in reach: floor(p,'rm-f-floor_field')
ringp=unary_union(ring)
def pieces(g): 
    g=linemerge(g) if g.geom_type=='MultiLineString' else g
    return [x for x in G(g) if x.length>5]
RU=unary_union(R)
near=[p for p in R if p.distance(unary_union(reach))<2]
for c in pieces(cave.exterior.difference(RU.buffer(.4))):
    west=c.distance(Point(650,975))<60; line(c.coords,c.is_ring,pale=not west)
fence=[(622,970),(597,927),(548,912),(508,918),(459,939),(432,982),(432,1030),(463,1073),(504,1085),(556,1092),(606,1079),(634,1044)]
ends=[cave.exterior.interpolate(cave.exterior.project(Point(p))) for p in((627,963),(638,1052))]
fence=[(ends[0].x,ends[0].y)]+fence[1:-1]+[(ends[1].x,ends[1].y)]
line(fence,cls='rm-s-wall_built')
area('platform')
floor(built,'rm-f-floor_built')
line(rimN); line(rimS)
line([wpN,NW],cls='rm-s-wall_built'); line([wpS,SW],cls='rm-s-wall_built')
line([(1532,1004)]+[(1553,1004)],cls='rm-s-wall_built'); line([(1532,1052),(1553,1052)],cls='rm-s-wall_built')
line(statue.exterior.coords,True)
area('outer-cave')
for p in ring: floor(p,'rm-f-floor_field')
edge=unary_union([plat.exterior.buffer(.4),Polygon(cave.exterior.buffer(9).exterior,[cave.exterior]).buffer(.4)])
line(pocket.exterior.coords,True,pale=True)
cuts=[c for c in cuts if not LineString(c).buffer(1).intersects(pocket.buffer(-4))]
from shapely.ops import polygonize
nearlines=[]
for p in near:
    cl=[LineString(c) for c in cuts if LineString(c).distance(p)<1]
    cl=[LineString([(a[0]-(b[0]-a[0])*.1,a[1]-(b[1]-a[1])*.1),(b[0]+(b[0]-a[0])*.1,b[1]+(b[1]-a[1])*.1)]) for a,b in (l.coords for l in cl)]
    cells=list(polygonize(unary_union([p.exterior]+cl))); rf=unary_union(reach+[built])
    A=[c for c in cells if c.intersection(rf.buffer(1.5)).length>12]
    full=unary_union([c.exterior for c in A]).difference(edge); rest=unary_union([c.exterior for c in cells]).difference(unary_union([c.exterior for c in A]).buffer(.01)).difference(edge)
    for g,pl in((full,False),(rest,True)):
        for c in pieces(g): line(c.simplify(1).coords,c.is_ring,pale=pl)
cuts=[c for c in cuts if not any(LineString(c).distance(p)<1 for p in near)]
for p in R:
    if p in near: continue
    g=p.exterior.difference(edge)
    for c in pieces(g): line(c.coords,c.is_ring,pale=p not in near)
for c in cuts:
    line(c,pale=not any(LineString(c).distance(p)<1 for p in near))
# ledge where the raised ground is wider than a shelf
step=nd.binary_opening(H>2.4,disk(4))
for p in polys(step&al,2.4,1500):
    for r in [p.exterior]+list(p.interiors):
        g=r.intersection(cave.buffer(-15)).difference(unary_union([RU,plat]).buffer(14))
        for c in pieces(g):
            if c.length>70:
                a,b=c.coords[0],c.coords[-1]; pr=[cave.exterior.interpolate(cave.exterior.project(Point(q))) for q in(a,b)]
                print('ledge',round(c.length),[round(v) for v in c.bounds]); line([(pr[0].x,pr[0].y)]+list(c.coords)+[(pr[1].x,pr[1].y)],pale=True,id_='ledge')
import itertools
src=open('drawing.svg').read(); n=itertools.count(1); body=''
names={'cave':'Entrance Cave','platform':'Platform','outer-cave':'Outer Cave'}
for k in('outer-cave','cave','platform'):
    body+=f'<g id="{k}" data-name="{names[k]}">\n'
    for i,x in areas[k]: body+=f'<path id="{i or "wall"}-{next(n)}" {x}/>\n'
    body+='</g>\n'
open('out/drawing.svg','w').write(src.replace('</svg>',body+'</svg>'))

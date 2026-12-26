import pickle,re,numpy as np,shapely
from PIL import Image
from shapely.geometry import *
from shapely.geometry.polygon import orient
from shapely.ops import unary_union,linemerge
from scipy import ndimage as nd
exec(open('scratch/base.py').read().split("def H(t)")[0].split('print(')[0])
D=pickle.load(open('scratch/base.pkl','rb'));F,C,G,river,PL,PI,cave,r0=[D[k] for k in('F','C','G','river','PL','PI','cave','r0')]
S=2048;alpha=~np.isnan(F)
from PIL import ImageDraw
def ras(g):
    im=Image.new('1',(S,S));d=ImageDraw.Draw(im)
    for p in getattr(g,'geoms',[g]): d.polygon(list(p.exterior.coords),fill=1)
    return np.asarray(im).copy()
def B(x0,y0,x1,y1):
    k=np.zeros((S,S),bool);k[y0:y1,x0:x1]=1;return k
disk=lambda r:np.hypot(*np.mgrid[-r:r+1,-r:r+1])<=r+.3
def LS(*p,w=4.5,cap=2): return LineString(p).buffer(w,cap_style=cap,quad_segs=2)
# --- river
river=river&~B(1090,580,1150,640)
for g in [Polygon([(728,986),(748,986),(748,997),(728,997)]),LS((845,990),(860,994),w=5.5),LS((1209,1119),(1226,1119),w=5.5),
          LS((1222,610),(1231,612),(1240,619),(1244,630),w=4),LS((1244,628),(1247,650),(1250,672),w=5),LS((1376,1184),(1396,1184),(1412,1188),w=4),LS((1309,832),(1306,846),(1298,855),w=4)]: river|=ras(g)
river=nd.binary_opening(nd.binary_closing(river,disk(3)),disk(2))
river[:,540:731]=0
xs=np.arange(556,732);cy=np.array([np.nonzero(alpha[975:1010,x])[0].mean()+975 if alpha[975:1010,x].any() else 992 for x in xs]);cy[xs>722]=992.5
cy=nd.gaussian_filter1d(cy,8)
for x,c in zip(xs,cy): river[int(round(c-4.5)):int(round(c+4.5)),x]=1
near=nd.distance_transform_edt(~river)
G=G|(alpha&(near<=6)&(B(555,960,1062,1126)))
G&=~river
bk=B(556,975,1062,1126)&(nd.distance_transform_edt(~river)<=12)&B(731,990,1062,1126)
thin=nd.label(G&~nd.binary_opening(G,disk(3))&bk)[0]
for i,z in enumerate(nd.sum(thin>0,thin,range(1,thin.max()+1))):
    if z>25: river|=thin==i+1
G&=~river
G&=~B(1100,690,1140,716)|(np.nan_to_num(F,nan=99)>15)
# --- side caves off the open ground
stubs={'nw':[(979,668),(988,641)],'w-path':[(936,787),(959,794)],'sw-n':[(810,1114),(802,1089)],'sw-e':[(936,1129),(959,1121)],'sw-se':[(934,1296),(959,1307)],
 's-n':[(1066,1175),(1058,1153)],'s-sw':[(1068,1384),(1058,1406)],'s-se':[(1105,1384),(1115,1406)]}
for p in stubs.values():
    (x0,y0),(x1,y1)=p;b=B(min(x0,x1)-14,min(y0,y1)-14,max(x0,x1)+14,max(y0,y1)+14)
    o=nd.binary_opening(G,disk(6)); G=np.where(b,o,G)
# ponds
pond=[]
for x0,y0,x1,y1,h in((792,660,826,696,17.5),(728,1284,762,1316,7)):
    m=B(x0,y0,x1,y1)&alpha&(np.nan_to_num(F,nan=99)<h); m=nd.binary_opening(m,disk(2));pond.append(m)
    G|=nd.binary_dilation(m,disk(4))
pondm=pond[0]|pond[1]
L=np.zeros((S,S),np.uint8);L[G]=1
PL[1029:,1113:]=0; PL|=ras(box(1045,990,1084,1027))
hi=B(1150,700,1199,735)&(np.nan_to_num(F,nan=0)>20)&G; L[hi]=4
L[PL]=2;L[PI]=3;L[river]=0
wide=B(925,880,1146,1045)|B(1150,762,1215,836)|B(735,955,985,1000)|B(985,1000,1000,1100)
U=L>0
fillm=nd.binary_closing(U|river,disk(3))
wd=nd.binary_closing(U|river,disk(9))&wide; fillm|=wd
lens=nd.label(~U&~river&B(1090,884,1146,1016))[0]
fillm|=(lens>0)&(lens==lens[960,1118])
fillm&=~U&~river
idx=nd.distance_transform_edt(L==0,return_indices=True)[1]
L=np.where(fillm,L[idx[0],idx[1]],L)
# smooth ground outline a little; drop specks and holes
for k in(1,2,3,4):
    lab,n=nd.label(L==k)
    for i,s in enumerate(nd.sum(L==k,lab,range(1,n+1))):
        if s<230: L[lab==i+1]=0
lab,n=nd.label((L==0)&~river)
for i,(s,o) in enumerate(zip(nd.sum(L==0,lab,range(1,n+1)),nd.find_objects(lab))):
    if s<160:
        m=lab==i+1; L=np.where(m,L[idx[0],idx[1]],L)
L[river]=9; L[pondm]=8
def vec(m):
    r=[]
    ys,xs=np.nonzero(m)
    for y in np.unique(ys):
        x=np.sort(xs[ys==y]);c=np.split(x,np.nonzero(np.diff(x)>1)[0]+1)
        r+=[box(q[0],y,q[-1]+1,y+1) for q in c]
    return unary_union(r)
ks=[1,2,3,4,8,9];cov=[vec(L==k) for k in ks]
cov=shapely.coverage_simplify(cov,3.2)
cov=[shapely.set_precision(g,1) for g in cov]
R=dict(zip(ks,cov))
land=R[1]
# --- covered ways
cv={}
cm=nd.binary_closing(cave&B(940,780,1125,952),disk(3))|(cave&B(926,926,945,946))
lab,n=nd.label(cm);cm=lab==1+np.argmax(nd.sum(cm,lab,range(1,n+1)))
cv['caves-below']=[unary_union([vec(cm&~B(990,780,1015,800)).simplify(1.6),LS((950,935),(926,933),w=5),LS((1112,864),(1130,862),w=5),LS((998,806),(1006,791),w=6)])]
cb=~np.isnan(C)&B(1085,575,1155,724)
basin=vec(nd.binary_opening(cb&B(1085,575,1150,640),disk(8))).simplify(1.6)
basin=shapely.set_precision(basin,1)
tun=vec(nd.binary_opening(cb&B(1085,630,1155,718),disk(3))).simplify(1.4).union(LS((1118,708),(1119,722),w=5)).difference(basin)
cv['north-tunnel']=[tun]
cv['hut-tunnel']=[LineString([(1066,1028),(1067,1046),(1075,1056),(1092,1060),(1128,1057),(1165,1061),(1190,1057),(1214,1055)]).buffer(5.5,cap_style=2,join_style=1,quad_segs=2)]
cv['side-caves']=[LS(*p) for p in stubs.values()]+[LS((1034,1012),(1062,998)),LS((1128,1030),(1128,1063)),LS((1183,768),(1183,799))]
t1=vec(nd.binary_opening(alpha&B(958,1425,1116,1470),disk(2))).simplify(1.4);t2=vec(nd.binary_opening(alpha&B(1236,1378,1276,1540),disk(2))).simplify(1.4)
cv['closed-tunnels']=[t1,t2]
# --- bridges: polygon, built
def bar(a,b,w):
    p=LineString([a,b]).buffer(w,cap_style=2);return shapely.set_precision(p,1),[LineString([a,b]).offset_curve(s) for s in(w,-w)]
br={'earth-bridge':(bar((738,979),(737,1012),7),'field'),'plank-bridge-west':(bar((846,984),(857,1003),4),'built'),'plank-bridge-east':(bar((1218,1108),(1218,1131),4),'built'),
 'rope-bridge-north':(bar((1180,728),(1181,776),3),'built'),'rope-bridge-south':(bar((1124,877),(1163,828),3),'built')}
brU=unary_union([v[0][0] for v in br.values()])
out={};cnt={'f':0}
def d_of(g):
    s=[]
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon' or p.area<12: continue
        p=orient(p)
        for r in[p.exterior,*p.interiors]: s.append('M'+' L'.join(f'{round(x)},{round(y)}' for x,y in list(r.coords)[:-1])+' Z')
    return ' '.join(s)
def add(a,x): out.setdefault(a,[]).append(x)
def floor(a,g,layer,cls):
    cnt['f']+=1; add(a,f'<path id="floor-{cnt["f"]}" class="{cls}" data-layer="{layer}" d="{d_of(g)}"/>')
tr=[]
for m in re.finditer(r'<path id="(wall-\w+)"[^>]*?data-trace="(\w+)"[^>]*? d="([^"]+)"',open('walls.svg').read()):
    pts=[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',m[3])]
    tr.append((m[1],m[2],LineString(pts)))
used={};wn=[0];walls=[]
def lines(g):
    if g.is_empty: return []
    gs=[x for x in getattr(g,'geoms',[g]) if x.geom_type in('LineString','LinearRing')]
    if not gs: return []
    m=linemerge(gs) if len(gs)>1 else gs[0]
    return [x for x in getattr(m,'geoms',[m])]
def wall(a,g,cls='rm-s-wall',layer='walls',extra='',minlen=5,kind='wall'):
    for l in lines(g):
        if l.length<minlen: continue
        pts=[]
        for x,y in l.coords:
            q=(round(x),round(y))
            if not pts or pts[-1]!=q: pts.append(q)
        if len(pts)<2: continue
        b=l.buffer(4);c=sorted(((t[2].intersection(b).length,t[0]) for t in tr),reverse=True)[0]
        if c[0]>.45*l.length or c[0]>60: used[c[1]]=used.get(c[1],0)+1; i=c[1].replace('wall',kind)+f'.{used[c[1]]}'
        else: wn[0]+=1;i=f'{kind}-{wn[0]}'
        walls.append((i,l))
        add(a,f'<path id="{i}" class="{cls}" data-layer="{layer}"{extra} d="M'+' L'.join(f'{x},{y}' for x,y in pts)+'"/>')
FF='rm-f-floor_field';PA='rm-f-paper'
floor('valleys',unary_union([R[1],R[4]]).difference(box(1112,645,1150,694)),'floor-L0',FF)
hpf=R[1].intersection(box(1112,650,1150,694));floor('high-path',hpf,'floor-L1',FF)
floor('north-tunnel',basin,'floor-L0',FF)
floor('plateau',R[2],'floor-L1',FF);floor('rock-pillar',R[3],'floor-L1',FF)
upper=unary_union([R[2],R[3]])
mouths=[]
for a,gs in cv.items():
    for g in gs:
        base=unary_union([land,R[4]]) if a!='north-tunnel' else land.difference(box(1000,640,1200,712))
        if a=='north-tunnel': base=base.union(basin)
        if a=='hut-tunnel': base=base.union(box(1055,1020,1080,1032))
        shp=g.difference(base); shp=max(getattr(shp,'geoms',[shp]),key=lambda q:q.area)
        shp=shapely.set_precision(shp,1); mouths.append((a,g))
        floor(a,shp,'floor-L1' if a=='hut-tunnel' else 'floor-L0',PA)
        side=shp.boundary.difference(base.buffer(1.6))
        if a=='closed-tunnels': side=side.difference(unary_union([box(950,1400,962,1480),box(1230,1534,1280,1545)]))
        if a=='north-tunnel': side=side.difference(box(1130,620,1150,631.5))
        ex=' data-unreached="1"' if a=='closed-tunnels' else ''
        over=upper if a!='north-tunnel' else hpf
        if a=='hut-tunnel': over=Polygon()
        if a=='side-caves': over=over.union(cv['hut-tunnel'][0])
        wall(a,side.difference(over),'rm-s-trail',extra=ex)
        wall(a,side.intersection(over),'rm-s-trail',layer='walls-hidden',extra=ex)
mU=unary_union([g.buffer(-.7) if a!='caves-below' else g.buffer(-.7).intersection(unary_union([box(920,920,952,948),box(994,784,1016,806),box(1106,853,1126,875)])) for a,g in mouths])
mU_low=mU
# --- walls: shared arcs
bd=lambda k:R[k].boundary
opens=unary_union([v[0][0].buffer(-.5) for v in br.values()])
def cutm(g,low=True): 
    return g.difference(mU).difference(opens)
rv=R[9]
allf=unary_union([R[1],R[4],R[2],R[3]])
scen=unary_union([box(1150,570,1300,712),box(1323,1100,1480,1300)])
pd=R[8]
gw=unary_union([R[1],R[4],R[8]])
# outer + cliffs
outer=unary_union([gw,R[2],R[3],rv]).boundary
cl=[]
for i,j in((1,2),(1,3),(4,1),(4,2),(2,3)): cl.append(shapely.intersection(bd(i),bd(j)))
cut4=box(1160,697,1200,703)
cliff=unary_union([c for c in cl if not c.is_empty]).difference(cut4)
shore=bd(1).intersection(rv.boundary)
W_=cutm(outer.difference(unary_union([box(1150,570,1300,640),box(1205,640,1300,712),box(1323,1100,1480,1300)])).difference(box(540,970,562,1010)))
# the ground's wall over the north tunnel stays: the tunnel runs under the high path
hp=outer.intersection(box(1100,650,1150,692)); W_=W_.union(hp)
hb=box(1112,645,1150,694);wall('high-path',W_.intersection(hb));wall('valleys',W_.difference(hb)); wall('plateau',cutm(cliff))
wide_b=nd.binary_opening((L==1),disk(6)); wb=vec(wide_b).buffer(3)
s1=shore.intersection(wb).union(Polygon()); s2=shore.difference(wb)
sh=lines(shore)
ub=unary_union([br[k][0][0] for k in('earth-bridge','plank-bridge-west','plank-bridge-east')])
wsect=box(562,970,731,1012);shore=shore.difference(box(540,970,562,1012))
wall('river',shore.difference(ub).difference(wsect)); wall('river',shore.difference(ub).intersection(wsect),'rm-s-water_edge')
wall('river',shore.intersection(ub),layer='walls-hidden',minlen=3)
wall('river',rv.boundary.intersection(scen).difference(unary_union([box(1150,570,1300,578),box(1470,1100,1480,1300)])),'rm-s-water_edge')
wall('north-tunnel',basin.boundary.difference(LS((1139,627),(1139,640),w=4.5)))
# ledges in the open
led=[LineString(p) for p in(
 [(744,985),(751,976),(761,967),(776,966),(800,965),(824,966),(832,969),(839,972),(841,977),(835,988)],
 [(882,988),(883,979),(883,970),(912,970),(930,977),(955,978),(974,979)],
 [(1149,784),(1149,846),(1146,856),(1137,869),(1122,880)])]
for l in led:
    wall('valleys',l.difference(ub).difference(br['rope-bridge-south'][0][0]),kind='ledge')
    wall('valleys',l.intersection(br['rope-bridge-south'][0][0]),layer='walls-hidden',minlen=2,kind='ledge')
add('valleys','<path id="ledge-90" class="rm-s-slope" data-layer="slopes" d="M839,1205 L842,1198 L848,1194 L855,1195 L860,1201"/>')
# bridges
for n,((p,sd),k) in br.items():
    floor(n,p,'floor-L1',FF if k=='field' else 'rm-f-floor_built')
    if n=='earth-bridge': sd=[LineString([(724,982),(731,986),(730,1003),(725,1009)]),LineString([(745,985),(744,1003),(748,1012)])]
    for q in sd: wall(n,q,'rm-s-wall' if k=='field' else 'rm-s-wall_built')
# palisades, fence
pal=[LineString([(1242,1382),(1257,1382)]),LineString([(1112,1435),(1112,1450)]),LineString([(796,1237),(802,1241),(809,1249),(814,1264)])]
for l in pal: wall('palisades',l,'rm-s-wall_built')
# huts: octagons, open at two doors
import itertools;rid=itertools.count(200)
def hut(a,cx,cy,r,doors,layer='floor-L0'):
    o=Polygon([(round(cx+r*np.cos(t)),round(cy+r*np.sin(t))) for t in np.radians(np.arange(8)*45+22.5)])
    ln=o.boundary.difference(unary_union([LineString([(cx,cy),q]).buffer(3.2,cap_style=2) for q in doors]))
    for i,l in enumerate(lines(ln)):
        add(a,f'<path id="floor-{next(rid)}" class="rm-s-room" data-sub-area="{a}" data-layer="interiors" d="M'+' L'.join(f'{round(x)},{round(y)}' for x,y in l.coords)+'"/>')
hut('valley-hut',811,1222,14,[(840,1217),(782,1228)]);hut('plateau-hut',1068,1012,14,[(1072,980),(1064,1044)])
s=open('drawing.svg').read().replace('</svg>','')
nm=lambda a:a.replace('-',' ').capitalize()
for a in ['valleys','high-path','river','north-tunnel','caves-below','hut-tunnel','side-caves','closed-tunnels','plateau','rock-pillar',*br,'palisades','valley-hut','plateau-hut']:
    if a in out: s+=f'<g id="{a}" data-name="{nm(a)}">\n'+'\n'.join(out[a])+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n')
print({a:len(v) for a,v in out.items()})

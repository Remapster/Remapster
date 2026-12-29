from PIL import Image; import numpy as np, re
from scipy import ndimage as nd
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union, linemerge
import math
S=4
im=np.array(Image.open('heightmap.islands.webp')); al=im[...,3]>0
hm=-13.37+im[...,0]/255*(38.73+13.37)
def disk(r):
    y,x=np.mgrid[-r:r+1,-r:r+1]; return x*x+y*y<=r*r+r*.5
def opn(m,r): # r in img px, by distance transform
    e=nd.distance_transform_edt(np.pad(m,1,constant_values=False))[1:-1,1:-1]>r
    return nd.distance_transform_edt(~e)<=r
def cls(m,r): return ~opn(~m,r)
def ring(m,x0,y0,scale=S,tol=1.0,sig=1.5,holes=True,minhole=80):
    """polygons of a mask: marching contour through matplotlib-free tracing"""
    f=nd.gaussian_filter(np.pad(m,8).astype(float),sig*scale)
    import contourpy
    ls=contourpy.contour_generator(z=f).lines(0.5)
    ps=[Polygon([(x0+(x-7.5)/scale,y0+(y-7.5)/scale) for x,y in l]).buffer(0) for l in ls if len(l)>8]
    ps=sorted([p for p in ps if p.area>minhole],key=lambda p:-p.area)
    out=ps[0]
    if holes:
        for p in ps[1:]:
            if out.contains(p.representative_point()): out=out.difference(p)
    g=out.simplify(tol)
    rd=lambda c:[(round(x),round(y)) for x,y in c]
    return Polygon(rd(g.exterior.coords),[rd(i.coords) for i in g.interiors]).buffer(0)
def d_ring(c):
    c=list(c); return 'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in c[:-1])+' Z'
def d_line(c): return 'M'+' L'.join(f'{int(round(x))},{int(round(y))}' for x,y in c)
def d_poly(p): return ' '.join(d_ring(r.coords) for r in [p.exterior,*p.interiors])
G={}
def add(area,name,xml): G.setdefault((area,name),[]).append(xml)
nw=nf=0
def wall(area,name,d,extra=''):
    global nw; nw+=1
    add(area,name,f'<path id="wall-{nw}" class="rm-s-wall" data-layer="walls"{extra} d="{d}"/>')
def floor(area,name,d,cls_='rm-f-floor_field'):
    global nf; nf+=1
    add(area,name,f'<path id="floor-{nf}" class="{cls_}" data-layer="floor-L0" fill-rule="evenodd" d="{d}"/>')
def crop(m,b): return m[b[1]*S:b[3]*S,b[0]*S:b[2]*S]

MO=box(970,940,983,953).union(box(970,999,983,1008))
def crop_l(m,b): return m[(b[1]-B[1])*S:(b[3]-B[1])*S,(b[0]-B[0])*S:(b[2]-B[0])*S]
# ---- the big island
B=(770,670,1610,1290)
h=np.where(crop(al,B),crop(hm,B),-99)
void=~crop(al,B)
def lab_at(m,x,y):
    l,_=nd.label(m); i=l[(y-B[1])*S,(x-B[0])*S]; assert i,(x,y); return l==i
def px(m,x0,y0,x1,y1,v): m[(y0-B[1])*S:(y1-B[1])*S,(x0-B[0])*S:(x1-B[0])*S]=v
land=cls(h>-4.6,8); land=opn(land,16)
hill=(h>=2.3)|(void&False); px(hill,962,952,990,1001,True)   # the tunnel is drawn by hand
hill=opn(cls(hill,4),14)
f=opn(land&~hill,4)
l,n=nd.label(f)
print('parts',[(i+1,int((l[s]==i+1).sum()/16),[int(B[0]+s[1].start/4),int(B[1]+s[0].start/4),int(B[0]+s[1].stop/4),int(B[1]+s[0].stop/4)]) for i,s in enumerate(nd.find_objects(l)) if (l[s]==i+1).sum()>16*60])
seeds=[(940,1190),(940,1040),(920,780),(1555,910),(1118,1122),(1507,964),(1508,868)]
AREAS=[('big-island','Big Island'),('west-valley','West Valley'),('north-valley','North Valley'),('north-east-land','North-East Land'),('shelf','Shelf'),('shelf','Shelf'),('north-east-land','North-East Land')]
l,_=nd.label(f); lab=l; fs=[]
for x,y in seeds:
    d,ix=nd.distance_transform_edt(~((l>0)&np.isin(l,np.nonzero(np.bincount(l.ravel())>1500)[0])),return_indices=True)
    p=((y-B[1])*S,(x-B[0])*S); i=l[ix[0][p],ix[1][p]]; fs.append(l==i)
f=np.logical_or.reduce(fs)
Fs=[ring(m,B[0],B[1],tol=0.9,sig=1.0) for m in fs]
rp=lambda p:Polygon([(round(x),round(y)) for x,y in p.simplify(.6).exterior.coords],[[(round(x),round(y)) for x,y in r.coords] for r in p.interiors]).buffer(0)
Fs[2]=rp(Fs[2].union(LineString([(923,824),(913,838),(904,850)]).buffer(5.5)))   # the neck, wide enough to read as a way
Fs=Fs[:6]
U_=unary_union(Fs)
A=('big-island','Big Island')
PIT=(1344,1120)
OPEN=unary_union([box(880,680,922,698),box(918,680,935,709),box(1490,855,1520,867),MO])
def edges(area,g):
    L=LineString(g)
    D=L.difference(OPEN)
    if D.length>L.length-.5: wall(*area,d_ring(g)); return
    D=linemerge(D) if D.geom_type!='LineString' else D
    for q in getattr(D,'geoms',[D]):
        if q.length>6: wall(*area,d_line(q.coords)); print('open',area[0],q.coords[0],q.coords[-1])
for F,A in zip(Fs,AREAS):
    floor(*A,d_poly(F)); print(A[0],[int(v) for v in F.bounds],int(F.area))
    edges(A,F.exterior.coords)
    for r in F.interiors:
        p=Polygon(r); print('  hole',[int(v) for v in p.bounds])
        if p.contains(Point(PIT)): wall(*A,d_ring(r.coords),' data-pit="1"')
        else: edges(A,r.coords)
F=U_
def snapped(q):
    c=[(round(x),round(y)) for x,y in q.coords]
    for k in(0,-1):
        v=min((v for G_ in Fs for r in [G_.exterior,*G_.interiors] for v in r.coords),key=lambda v:math.dist(v,c[k]))
        if math.dist(v,c[k])<9: c=([tuple(v)]+c) if k==0 else (c+[tuple(v)])
    return c
# the land's rim where the hill itself falls to the open air
ll,_=nd.label(land); lm=ll==ll[(1190-B[1])*S,(940-B[0])*S]
R=ring(lm,B[0],B[1],tol=.9,sig=1.0)
rim=LineString(R.exterior.coords).difference(U_.buffer(3.5)).difference(box(921,600,1493,1000)).difference(box(1480,600,1530,877))
rim=linemerge(rim) if rim.geom_type=='MultiLineString' else rim
for q in getattr(rim,'geoms',[rim]):
    if any(math.dist(q.centroid.coords[0],p)<16 for p in((866,930),(1113,1135),(1489,1096),(1578,946))): continue
    if q.length>4: wall('hills','Hills',d_line(snapped(q))); print('rim',snapped(q)[0],snapped(q)[-1],int(q.length))
# the sunken land in the bay
sb=(1030,1090,1155,1216)
sm=crop(al,sb)&~crop_l(land,sb); sm=opn(sm,14); q,_=nd.label(sm); sm=nd.binary_fill_holes(q==q[(1180-1090)*S,(1090-1030)*S])
Q=LineString(ring(sm,sb[0],sb[1],tol=.9).exterior.coords).difference(U_.buffer(6)).difference(box(1060,1090,1155,1150))
Q=linemerge(Q) if Q.geom_type=='MultiLineString' else Q
for q in getattr(Q,'geoms',[Q]):
    if q.length>20: wall('sunken-land','Sunken Land',d_line(snapped(q)),' data-unreached="1"'); print('bay',snapped(q)[0],snapped(q)[-1],int(q.length))
# the hills' upper edges, as on the game map
H=('hills','Hills')
t=(h>=13)|(void&False)
t=cls(opn(t,8),12); t&=nd.distance_transform_edt(~f)>5.5*S
import contourpy
g=nd.gaussian_filter(np.pad(t,8).astype(float),7)
near=F.buffer(24).union(box(1495,862,1519,873).buffer(24))
for l in contourpy.contour_generator(z=g).lines(0.5):
    L=LineString([(B[0]+(x-7.5)/S,B[1]+(y-7.5)/S) for x,y in l]).simplify(1.0)
    if L.length<60: continue
    c=[int(v) for v in L.bounds]
    if not any(L.convex_hull.contains(Point(p)) for p in((1056,1074),(1149,1104),(927,975),(1200,1100))): continue
    whole=l[0][0]==l[-1][0] and Polygon(L.coords).area<9000
    N=L if whole else L.intersection(near)
    if N.geom_type!='LineString':
        N=linemerge([x for x in getattr(N,'geoms',[]) if x.geom_type=='LineString'])
    N=N.difference(unary_union([box(964,936,1000,1012),box(900,700,936,760)]))
    N=linemerge(N) if N.geom_type=='MultiLineString' else N
    for q in getattr(N,'geoms',[N]):
        if q.length<40: continue
        closed=q.coords[0]==q.coords[-1]
        wall(*H,d_ring([(round(x),round(y)) for x,y in q.coords]) if closed else d_line(q.coords))
        print('top',[int(v) for v in q.bounds],int(q.length),closed)
exec(open('scratch/hand.py').read())
# ---- the small islands
def isl(area,name,b,at,fl=True,extra='',r=8):
    m=crop(al,b); m=opn(cls(m,6),r); l,_=nd.label(m); i=l[(at[1]-b[1])*S,(at[0]-b[0])*S]; assert i,name
    m=nd.binary_fill_holes(l==i); P=ring(m,b[0],b[1],holes=False)
    if name=='Mound Island':
        c=[p for p in P.exterior.coords[:-1]]; bad=[k for k,p in enumerate(c) if p[0]<741 and p[1]>1274]
        st=next(k for k in bad if (k-1)%len(c) not in bad); n=[(657,1278),(667,1291),(690,1296),(717,1299),(723,1311),(735,1318),(742,1328)]
        c=[c[(st+len(bad)+j)%len(c)] for j in range(len(c)-len(bad))]
        if math.dist(c[-1],n[0])>math.dist(c[-1],n[-1]): n=n[::-1]
        P=Polygon(c+n); assert P.is_valid
        M=Polygon([(tuple(map(float,p.split(',')))) for p in re.search(r'id="wall-t53a65"[^>]* d="M([^"Z]*)',open('walls.svg').read())[1].replace(' L',' ').split()]).simplify(1)
        M=M.buffer(0).buffer(-13).buffer(13).simplify(1); P=P.buffer(0).union(M.buffer(6)).simplify(.8)
        P=Polygon([(round(x),round(y)) for x,y in P.exterior.coords]); M=max(getattr(M.buffer(1).buffer(-1),'geoms',[M.buffer(1).buffer(-1)]),key=lambda g:g.area); M=Polygon([(round(x),round(y)) for x,y in M.exterior.coords]).buffer(0); P=P.buffer(0); assert M.geom_type==P.geom_type=='Polygon'
        floor(area,name,d_poly(P.difference(M))); wall(area,name,d_ring(M.exterior.coords)); fl=False
    if fl: floor(area,name,d_poly(P))
    wall(area,name,d_ring(P.exterior.coords),extra); print(area,[int(v) for v in P.bounds],len(P.exterior.coords)); return P
isl('west-island','West Island',(480,1080,620,1230),(560,1130))
isl('leaf-island','Leaf Island',(575,995,640,1055),(607,1025))
isl('hook-island','Hook Island',(645,1085,740,1185),(680,1115))
isl('knoll-island','Knoll Island',(772,1150,830,1212),(805,1180),r=20)
BI=isl('mound-island','Mound Island',(650,1190,862,1340),(700,1270))
isl('square-island','Square Island',(1000,1255,1080,1335),(1040,1300))
isl('east-island','East Island',(1545,1066,1630,1172),(1590,1140))
isl('far-east-island','Far East Island',(1578,1224,1622,1275),(1600,1245))
isl('diamond-island','Diamond Island',(1249,1308,1310,1378),(1280,1340))
isl('corner-island','Corner Island',(1436,1278,1540,1376),(1480,1340))
U=' data-unreached="1"'
isl('sunken-land','Sunken Land',(1290,1192,1360,1273),(1340,1235),False,U)
isl('sunken-land','Sunken Land',(1364,1226,1393,1300),(1378,1265),False,U,r=14)
# ---- the southern islands that the cut took: from two views of the whole zone
def view(H_,fov):
    a=np.array(Image.open(f'views/view_1250_1390_yaw0_pitch-90_h{H_}_ofzone.png').convert('RGB')).astype(int)
    m=np.abs(a-SKY).sum(2)>20; m[-40:]=False
    Fc=1500/math.tan(math.radians(fov/2)); k=Fc/H_/.8
    m=nd.binary_opening(m,iterations=int(2*k)); l,_=nd.label(m); return l,Fc,k
SKY=np.array(Image.open('views/view_450_975_yaw0_pitch-90_h3000_ofzone.png').convert('RGB')).astype(int)[500,100]
V1=view(1000,60);V2=view(3000,22)
for area,name,(x,y),fl in [('south-island-1','South Island 1',(888,1385),1),('south-island-2','South Island 2',(1175,1390),1),('south-island-3','South Island 3',(1250,1435),1),('south-island-4','South Island 4',(1365,1390),1),('_check','Check',(1280,1340),1)]:
    ms=[]
    for l,Fc,k in(V1,V2):
        i=l[int(500+(y-1390)*k),int(1500+(x-1250)*k)]; assert i,(name,k); ms.append(l==i)
    # the rim away from the camera hides its own cliff: its offset in both views gives the height
    zs=[]
    for ax,c0,o in((1,1500,x-1250),(0,500,y-1390)):
        e=[(np.nonzero(m.any(1-ax))[0][-1 if o>0 else 0]-c0) for m in ms]
        q=e[0]/e[1]*V2[1]/V1[1]; zs.append(((q*1000-3000)/(q-1),abs(o)))
    print(area,[(round(a),b) for a,b in zs]); z=max(zs,key=lambda v:v[1])[0]
    s=V2[1]/(3000-z)/.8
    P=ring(opn(ms[1],2.2*s),1250-1500/s,1390-500/s,scale=s,holes=False)
    print(area,'z',round(z),[int(v) for v in P.bounds],int(P.area))
    if area[0]!='_': floor(area,name,d_poly(P)); wall(area,name,d_ring(P.exterior.coords))
a=np.array(Image.open('views/view_1620_1388_yaw0_pitch-90_h3000_ofzone.png').convert('RGB')).astype(int); b=np.array(Image.open('views/view_1620_1388_yaw0_pitch-90_h1000_ofzone.png').convert('RGB')).astype(int)
ms=[]
for v in(b,a):
    m=np.abs(v-SKY).sum(2)>20; m[-40:]=False; m=opn(m,25); l,_=nd.label(m); ms.append(l==l[500,600])
F1,F2=600/math.tan(math.radians(7)),600/math.tan(math.radians(2.3))
w=[np.ptp(np.nonzero(m.any(0))[0]) for m in ms]; q=w[0]/w[1]*F2/F1; z=(q*1000-3000)/(q-1); s=F2/(3000-z)/.8
P=ring(ms[1],1620-600/s,1388-500/s,scale=s,holes=False); print('south5 z',z,P.bounds)
floor('south-island-5','South Island 5',d_poly(P)); wall('south-island-5','South Island 5',d_ring(P.exterior.coords))
s=open('drawing.svg').read(); body=''
for (a,n),els in G.items(): body+=f'<g id="{a}" data-name="{n}">\n'+'\n'.join(els)+'\n</g>\n'
open('out/drawing.svg','w').write(s.replace('</svg>',body+'</svg>'))

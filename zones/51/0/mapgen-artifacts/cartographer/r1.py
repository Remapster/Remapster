import sys; sys.path[:0]=['.','scratch']
exec(open('scratch/r1geo.py').read().split('m=ras(floor)')[0])
import measure
from shapely.ops import linemerge, substring, nearest_points
m=ras(floor); disk=lambda r:(np.hypot(*np.mgrid[-r:r+1,-r:r+1])<=r)
get=lambda i:[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',next(d for a,c,l,d in P if a==i))]
oldC=unary_union([LineString(get('wall-%d'%k)+(get('wall-8')[:1] if k==8 else [])) for k in (6,7,8)])
TR=G['edgeN'].buffer(-3)
realC=unary_union([g for g in parts(oldC.intersection(TR).intersection(edge.buffer(3))) if g.geom_type=='LineString' and g.length>=14])
dW=np.minimum(dW,nd.distance_transform_edt(~ras(realC)))
nz=.6*noise(5,20)+.8*noise(11,10)
new=nd.gaussian_filter(m.astype(float),13)-(.29+.12*np.clip(nz,-1.6,1.6))
old=nd.gaussian_filter(m.astype(float),3)-.5
w=np.clip((dW-4)/15,0,1); F=(w*new+(1-w)*old)>0
F&=nd.distance_transform_edt(~m)<=20
islet=Polygon([(1232,1541),(1262,1528),(1290,1533),(1318,1525),(1342,1531),(1357,1552),(1360,1580),(1373,1606),(1384,1640),(1381,1672),(1373,1700),(1372,1730),(1362,1760),(1358,1795),(1347,1826),(1322,1842),(1303,1858),(1290,1860),(1280,1850),(1271,1820),(1262,1801),(1240,1804),(1218,1796),(1206,1776),(1202,1750),(1182,1733),(1152,1716),(1128,1702),(1113,1680),(1117,1660),(1135,1638),(1144,1612),(1140,1590),(1148,1570),(1172,1561),(1198,1566),(1216,1556)])
giw=Polygon([(676,672),(678,645),(693,632),(699,612),(690,590),(688,572),(700,552),(698,532),(708,512),(728,502),(750,508),(768,500),(786,505),(800,519),(812,536),(836,554),(850,574),(872,592),(893,601),(903,622),(909,650),(922,668),(944,680),(960,700),(960,735),(700,735)])
isB=ras(islet.buffer(60)); 
F=(F&~isB)|(F&ras(islet))|(m&isB)
bay=ras(Polygon([(498,840),(500,850),(525,861),(555,855),(585,867),(612,860),(634,846),(630,835)]))
land=((~ras(S))&~ras(seaP.buffer(3))&~isB&~(bay&~F))|ras(islet)|ras(giw)|F
# narrow paper left between floor and shore becomes floor
gap=land&~F; wide=nd.binary_opening(gap,disk(10)); nar=gap&~nd.binary_dilation(wide,iterations=3)&(nd.distance_transform_edt(~m)<=24)
F|=nar
g2=land&~F; l_,n_=nd.label(g2); s_=np.bincount(l_.ravel()); sm_=np.isin(l_,[i for i in range(1,n_+1) if s_[i]<1300]); shore=nd.binary_dilation(~land,iterations=4); keep=set(np.unique(l_[sm_&shore]))-{0}
F|=np.isin(l_,list(keep))
land|=nd.binary_dilation(m,iterations=3)&~ras(realC.buffer(5))
def big(x,a):
    l,n=nd.label(x); s=np.bincount(l.ravel()); return np.isin(l,[i for i in range(1,n+1) if s[i]>a])
land=nd.gaussian_filter(np.pad((land|F).astype(float),20,mode='edge'),4)[20:-20,20:-20]>.47; land=big(land,4000); land=~big(~land,4000)
F=(nd.gaussian_filter(F.astype(float),3.5)>.5); F|=(nd.distance_transform_edt(land)<=5)&nd.binary_dilation(F,iterations=6); F&=land
g3=land&~F; F|=g3&~nd.binary_dilation(nd.binary_opening(g3,disk(8)),iterations=3)&(nd.distance_transform_edt(~m)<=24)
F=big(F,4000); F=~big(~F,300)
fp=measure.mask_polygon(F,1,(0,0)); lp=measure.mask_polygon(land&~F,1,(0,0))
A=parts(fp)+parts(lp); A2=list(shapely.coverage_simplify(A,3.5)); nf=len(parts(fp))
mp={}
for p in parts(unary_union(A2)):
    c=[tuple(np.round(q)) for q in p.exterior.coords][:-1]; last=c[0]
    for q in c[1:]:
        if np.hypot(q[0]-last[0],q[1]-last[1])<6: mp[q]=last
        else: last=q
def rnd(g):
    f=lambda r:[mp.get(q,q) for q in (tuple(np.round(z)) for z in r.coords)]
    return shapely.make_valid(Polygon(f(g.exterior),[f(r) for r in g.interiors]))
FL=unary_union([rnd(g) for g in A2[:nf]]); LD=unary_union([rnd(g) for g in A2]).buffer(.01).buffer(-.01)
FL=unary_union([g for g in parts(FL) if g.area>400])
print('walked ground outside land', round(sum(p.area for p in parts(floor.difference(LD)))), 'outside floor',round(floor.difference(FL).area),'parts',len(parts(FL)))
# --- coast
nof=unary_union([G['nof'],box(0,0,300,300),box(0,1935,2048,2048)]); far=unary_union([LineString(get('wall-4')),LineString(get('wall-5'))]).buffer(8)
cl=[]
for p in parts(LD):
    for r in [p.exterior,*p.interiors]:
        cl+=[g for g in parts(LineString([tuple(np.round(q)) for q in r.coords]).difference(nof)) if g.geom_type=='LineString']
cl=[g for g in parts(linemerge(MultiLineString(cl))) if g.length>40 and not far.contains(g)]
ids={}
for k in (6,7,8):
    o=LineString(get('wall-%d'%k)); g=max(cl,key=lambda c:c.intersection(o.buffer(22)).length); ids['wall-%d'%k]=g
print([(k,round(g.length),g.is_ring) for k,g in ids.items()],'other',[(round(g.length),[round(v) for v in g.bounds]) for g in cl if not any(g is x for x in ids.values())])
CU=unary_union(cl)
src=re.sub(r'<path id="wall-[123]"[^>]*/>\n?','',src)
fmt=lambda c:' L'.join(f'{round(x)},{round(y)}' for x,y in c)
def setd(i,d):
    global src
    src,n=re.subn(r'(<path id="%s"[^>]*? d=")[^"]*'%re.escape(i),lambda q:q[1]+d,src); assert n==1,i
for i,g in ids.items(): c=list(g.coords); setd(i,'M'+(fmt(c[:-1])+' Z' if g.is_ring else fmt(c)))
# --- floor
bhP=LineString([(1359.5,767),(1359.5,719.5),(1328,719.5),(1328,702)]).buffer(4.5,cap_style=2,join_style=2); pu=unary_union(G['ponds'])
fl0=[p for p in parts(FL.difference(unary_union([bhP,box(1548,780,1650,868),pu]))) if p.area>400]
fl0.sort(key=lambda p:-p.area); print('floor pieces',[(round(p.area),[round(v) for v in p.bounds]) for p in fl0])
isl=max(fl0,key=lambda p:p.intersection(islet).area); main=[p for p in fl0 if p is not isl]
dp=lambda p:' '.join('M'+fmt(list(r.coords)[:-1])+' Z' for r in [p.exterior,*p.interiors])
o1=Polygon(get('floor-1')[:3]); setd('floor-1',' '.join(dp(p) for p in main)); setd('floor-2',dp(isl))
# --- ledge ends: reach the moved shore, and stay inside the floor
lim=FL.buffer(2.5); ch=[]
OTH=[(i,LineString(get(i))) for i,c,l,d in P if l=='walls' and c=='rm-s-wall' and i not in ['wall-%d'%k for k in range(1,9)]]
for i,c,l,d in P:
    if l!='walls' or c!='rm-s-wall' or d.endswith('Z') or i in ['wall-%d'%k for k in range(1,9)]: continue
    q=get(i); L=LineString(q); L0=L
    t=[g for g in parts(L.intersection(lim)) if g.geom_type=='LineString']
    if t and 0<L.length-max(g.length for g in t)<22: L=max(t,key=lambda g:g.length)
    x=[tuple(map(round,z)) for z in L.coords]
    for e in (0,-1):
        p=Point(x[e]); 
        if Point(L0.coords[e]).distance(oldC)<=8 and 1<p.distance(CU)<=28:
            if any(j!=i and o.distance(p)<5 for j,o in OTH): continue
            z=nearest_points(CU,p)[0]; z=(round(z.x),round(z.y)); a=x[1] if e==0 else x[-2]; u=np.subtract(x[e],a); v=np.subtract(z,x[e])
            if np.dot(u,v)<.5*np.hypot(*u)*np.hypot(*v): continue
            x.insert(0 if e==0 else len(x),z)
    if x!=[tuple(map(round,z)) for z in q] and len(x)>1: setd(i,'M'+fmt(x)); ch.append(i)
print('ledge ends',ch)
# --- the two tunnels at the sea
LS=LD.buffer(-6)
for ex in ('z1fo','z1fc'):
    q=next(t for t in G['tun'] if t['exit']==ex); c=q['c'].simplify(2.2); d=q['d']*c.length/q['c'].length
    a=c.interpolate(d); b=c.interpolate(d+8); v=np.array([b.x-a.x,b.y-a.y])/8; v=np.sign(np.round(v)) ; best=0
    for n in range(4,35):
        if LS.contains(LineString([a,(a.x+v[0]*n,a.y+v[1]*n)]).buffer(4.5,cap_style=2)) : best=n
        elif n>best+1: break
    pol=LineString([a,(a.x+v[0]*best,a.y+v[1]*best)]).buffer(4.5,cap_style=2)
    i=max((i for i,cc,l,_ in P if l=='context' and cc=='rm-f-paper'),key=lambda i:Polygon(get(i)).buffer(0).intersection(LineString([a,(a.x+v[0]*20,a.y+v[1]*20)]).buffer(4)).area)
    print(ex,i,'length',best,(a.x,a.y),v); setd(i,dp(pol))
open('out/drawing.svg','w').write(src)
print('outside land at',[(round(p.area),[round(v) for v in p.bounds]) for p in parts(floor.difference(LD)) if p.area>8])
print('outside floor at',[(round(p.area),[round(v) for v in p.bounds]) for p in parts(floor.difference(FL)) if p.area>25])

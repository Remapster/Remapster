import sys;sys.path[:0]=['.','scratch']
import build;from build import *
from edits import *;import fit as ft
PT=shapely.points(FX,FY) if 0 else None
def dist(l):
    l=LineString(l).segmentize(.1);x0,y0,x1,y1=l.buffer(2.5).bounds;D=np.full(F.shape,9.)
    a,b=int((y0-o[1])*K),int((y1-o[1])*K);c,d=int((x0-o[0])*K),int((x1-o[0])*K)
    D[a:b,c:d]=shapely.distance(shapely.points(FX[a:b,c:d],FY[a:b,c:d]),l);return D
def rnd(l):  # round the corners of a hand line
    c=np.array(l);
    for _ in range(2 if len(c)>2 else 0): c=np.vstack([c[:1],np.stack([c[:-1]*.75+c[1:]*.25,c[:-1]*.25+c[1:]*.75],1).reshape(-1,2),c[-1:]])
    return c
G=F.copy()
for l,w in CUT:G=np.maximum(G,(w/2-dist(rnd(l)))*40)
for l,w in JOIN:G=np.minimum(G,(dist(rnd(l))-w/2)*40)
for l,w in UNDER:
    d=dist(rnd(l));L_=LineString(rnd(l));e=.6
    side=shapely.contains_xy(L_.buffer(w/2+.5,cap_style='flat'),FX,FY)   # open at its two ends
    G=np.where(side,np.maximum(G,(w/2+.42-d)*40),G);G=np.minimum(G,(d-w/2)*40)
R=poly_of(G)
old=shapes('scratch/prev.svg','floor-(30[1-9]|3[1-9]|4)');OT=unary_union([p for _,p in old])
pl0=dict(shapes('scratch/prev.svg','floor-200'))['floor-200'];hole=Polygon(max((Polygon(r) for r in pl0.interiors),key=lambda z:z.area).exterior)
OB=[]
for m in re.finditer(r'<path id="wall-[^>]* d="([^"]+)"',open('scratch/prev.svg').read()):
    r=rings(m[1])
    if m[1].strip().endswith('Z') and len(r[0])>2:OB.append(Polygon(r[0]).buffer(0))
OB=unary_union(OB)
hz=np.where(fin,h,0);cw=nd.gaussian_filter(fin.astype(float),1.6)+1e-6;hs=nd.gaussian_filter(hz,1.6)/cw
hs=nd.zoom(hs,Z,order=1,mode='nearest',grid_mode=True);SPLIT=-18.1
for l,w in UNDER:hs=np.where(dist(rnd(l))<w/2+.2,-16.,hs)
inh=shapely.contains_xy(hole.buffer(1.2),FX,FY);rise=np.clip((hs-SPLIT)*20,-12,12)
RP=poly_of(np.where(inh,np.maximum(G,rise),G));RT=poly_of(np.where(inh,np.maximum(G,-rise),12))
seam=np.argwhere((G<-0)&inh&(abs(hs-SPLIT)<.04));l_,n_=nd.label((G<0)&inh&(abs(hs-SPLIT)<.12),np.ones((3,3)))
if __name__=='__main__':
    for i,sl in enumerate(nd.find_objects(l_),1):
        q=l_[sl]==i;x=FX[sl][q];y=FY[sl][q];L=np.hypot(np.ptp(x),np.ptp(y))
        if L>.2:print('contact (%.1f,%.1f)-(%.1f,%.1f) long %.1f'%(x.min(),y.min(),x.max(),y.max(),L))
far=box(1238,1012,1390,1190).difference(hole.buffer(1.5))
plain=[p for p in polys(RP) if p.intersects(far) and p.intersection(far).area>5]
tor=[p for p in polys(RT) if p.representative_point().within(hole.buffer(.5))]
TOPLAIN=[(1296,1033.7),(1300,1034.3),(1298,1033.8),(1262.8,1040),(1262,1045),(1256,1071),(1257.5,1077),(1366.8,1074),(1358,1170),(1252.7,1068)]
mv=[p for p in tor if any(p.distance(shapely.Point(q))<.35 for q in TOPLAIN) and p.area<9];tor=[p for p in tor if p not in mv];plain+=[p.buffer(.05) for p in mv]
def clean(p,mn=.8):
    q=[]
    for r in p.interiors:
        z=Polygon(r)
        if z.area<mn or (z.area<9 and z.intersection(OT).area>.85*z.area):continue
        q.append(r)
    return Polygon(p.exterior,q)
tor=[clean(p) for p in tor if not any(p.distance(shapely.Point(q))<.5 and p.area<5 for q in DROP)];tor=[q for p in tor for q in polys(p.difference(OB))]
tor=[p for p in tor if p.area>=1.3]
unary_union(plain);open('scratch/tor.wkb','wb').write(shapely.to_wkb(shapely.MultiPolygon(tor)));open('scratch/plain.wkb','wb').write(shapely.to_wkb(unary_union(plain)));open('scratch/raw.wkb','wb').write(shapely.to_wkb(shapely.MultiPolygon(polys(R))))
print('tor',len(tor),round(sum(p.area for p in tor)),'plain',len(plain),[(round(p.area,1),tuple(round(v) for v in p.representative_point().coords[0])) for p in sorted(tor,key=lambda p:-p.area)])
print('to plain',[(round(p.area,1),tuple(round(v) for v in p.representative_point().coords[0])) for p in mv])
def ring(r,sig=.3,tol=.13):
    a=Polygon(r).area;c=ft.smooth(np.asarray(r.coords),sig if a>3 else .15)
    for t in(tol,.17,.2):
        q=ft.fit(c,tol=t)
        if q and len(q)>3 and Polygon(q).is_valid:return q
    q=np.round(np.asarray(LineString(np.vstack([c,c[:1]])).simplify(.12).coords)[:-1]/.25)*.25;q=[tuple(a) for i,a in enumerate(q) if tuple(a)!=tuple(q[i-1])]
    return q if len(q)>3 and Polygon(q).is_valid else None
if __name__=='__main__':
    bigfirst=sorted(tor,key=lambda p:-p.area);sm=[]
    for i,p in enumerate(bigfirst):
        r=unary_union(bigfirst[i+1:]);q=polys(p.difference(r.buffer(.38)));sm+=[z for z in q if z.area>=1.3]
    tor=sm;TU=unary_union(tor);meet=unary_union([shapely.Point(c).buffer(r) for c,r in MEET])
    PL=unary_union(plain).difference(TU.buffer(.36).difference(meet))
    near=TU.buffer(.3).intersection(meet).intersection(PL.buffer(.3));PL=unary_union([PL,near])
    zone=unary_union([hole.buffer(1.),shapely.Point(1262.3,1026.6).buffer(4.3)])
    hn=max(polys(zone.difference(PL)),key=lambda p:p.area);hn=Polygon(hn.exterior)
    hn=max(polys(hn.buffer(-.18).buffer(.36).buffer(-.18)),key=lambda p:p.area)
    HN=Polygon(ring(hn.exterior));print('foot',HN.is_valid,len(HN.exterior.coords),[round(v,1) for v in HN.bounds])
    open('scratch/HN.wkb','wb').write(shapely.to_wkb(HN));open('scratch/plain.wkb','wb').write(shapely.to_wkb(box(1240,1014,1390,1190).difference(HN)))
    T=[]
    for p in tor:
        e=ring(p.exterior)
        if not e:print('no fit',p.bounds,p.area);continue
        I=[ring(r) for r in p.interiors];z=Polygon(e,[i for i in I if i])
        if not z.is_valid:print('invalid',shapely.is_valid_reason(z),p.bounds);z=max(polys(shapely.make_valid(z)),key=lambda t:t.area)
        T.append(z)
    open('scratch/T.wkb','wb').write(shapely.to_wkb(shapely.MultiPolygon(T)))
    for i,a in enumerate(T):
        for b in T[:i]:
            d=a.distance(b)
            if d<.2:print('close %.2f'%d,[round(v,1) for v in (a.buffer(.25).intersection(b.buffer(.25))).bounds],round(a.area,1),round(b.area,1))
    print('done',len(T),sum(len(p.exterior.coords)+sum(len(r.coords) for r in p.interiors) for p in T))

    for p in T:
        z=p.distance(HN.exterior) if not p.intersects(HN.exterior) else 0
        if z<.2:print('at the ground',[round(v,1) for v in p.buffer(.2).intersection(HN.exterior.buffer(.2)).bounds])

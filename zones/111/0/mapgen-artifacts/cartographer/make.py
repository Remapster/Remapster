import sys; sys.path.insert(0,'scratch')
from build import *
from shapely.ops import polygonize, nearest_points, snap
from shapely import STRtree
STEEP=1.0; TOL=1.1
gate=(1212,513,1284,592)
z=hf.copy(); yy,xx=np.mgrid[0:h.shape[0],0:h.shape[1]]; px=X0+(xx+.5)/4; py=Y0+(yy+.5)/4
z[nan]=150.
ingate=(px>gate[0])&(px<gate[2])&(py>gate[1])&(py<gate[3]); z[ingate]=-19
z[nan&(px>1168)&(px<1326)&(py>505)&(py<592)]=-19
z=ndi.gaussian_filter(z,4)
gy,gx=np.gradient(z); g=np.hypot(gx,gy)*4
def at(a,x,y): return a[np.clip(((y-Y0)*4).astype(int),0,a.shape[0]-1),np.clip(((x-X0)*4).astype(int),0,a.shape[1]-1)]
frame=box(X0+1,Y0+1,X1-1,Y1-1)
alll=[];steep=[]
for lev in (-6,14,34,54,74,94,114):
    for l in lines_at(z,float(lev)):
        L=LineString(l)
        closed=L.is_ring
        if closed and L.length<45: continue
        alll.append(L)
        ok=at(g,l[:,0],l[:,1])>STEEP
        # keep the steep runs, closing breaks under 4 px
        runs=[];cur=[l[0]]
        for i in range(1,len(l)):
            if ok[i] or ok[i-1]: cur.append(l[i])
            else:
                if len(cur)>1: runs.append(cur)
                cur=[l[i]]
        if len(cur)>1: runs.append(cur)
        merged=[]
        for r in runs:
            if merged and np.hypot(*(np.array(merged[-1][-1])-r[0]))<4: merged[-1]+=list(r)
            else: merged.append(list(r))
        if closed and len(merged)>1 and np.hypot(*(np.array(merged[-1][-1])-merged[0][0]))<4:
            merged[0]=merged[-1]+merged[0]; merged.pop()
        for r in merged:
            r=LineString(r)
            if r.length>8: steep.append((lev,r))
faces=list(polygonize(unary_union([frame.exterior,*alll])))
W0=unary_union(W[:1])
ext=[f for p in (Point(915,1264),Point(1200,560)) for f in faces if f.contains(p)]
print('extra',[(round(f.area),[round(v) for v in f.bounds]) for f in ext])
pits=[f for f in faces if 90<f.area<900 and any(f.buffer(6).contains(Point(p)) for p in ((1040,1104),(1232,844),(943,1326)))]
led=largest(ext[0].intersection(box(884,1252,951,1278)));print('led',led.area,led.bounds); basin=ext[1].intersection(box(1160,495,1330,592))
F=W0.buffer(3.2).buffer(-3.2)
F=Polygon(F.exterior)                    # posts, boulders, pits: filled
F=F.union(basin).union(led).buffer(1.5).buffer(-1.5).buffer(-1.6).buffer(1.6)
F=unary_union([p for p in getattr(F,'geoms',[F]) if p.intersects(W0) or p.intersects(led)])
print('floor',[(round(p.area),[round(v) for v in p.bounds]) for p in getattr(F,'geoms',[F])])
F=unary_union([Polygon(p.exterior,[i for i in p.interiors if Polygon(i).area>300]) for p in getattr(F,'geoms',[F])])
# the two exit tunnels: 2 px wider on each side, so that their walls do not touch when drawn
TUN=unary_union([box(545,1300,694,1385),box(1000,1405,1092,1600)])
END=unary_union([box(500,1300,F.bounds[0],1345),box(1000,F.bounds[3],1092,1620)])
F=F.union(F.intersection(TUN).buffer(2)).difference(END).buffer(1).buffer(-1)
print('holes',[(round(Polygon(i).area),[round(v) for v in Polygon(i).bounds]) for p in getattr(F,'geoms',[F]) for i in p.interiors])
print('pits',[(round(p.area),[round(v) for v in p.bounds]) for p in pits])
inner=[]
core=F.buffer(-2.5).difference(unary_union([TUN.buffer(4),*[p.buffer(4) for p in pits]]))
for lev,r in steep:
    c=r.intersection(core)
    if c.is_empty: continue
    c=linemerge(c) if c.geom_type=='MultiLineString' else c
    for q in getattr(c,'geoms',[c]):
        if q.geom_type=='LineString' and q.length>9: inner.append((lev,q))
print('inner',len(inner))
if __name__=='__main__':
    from PIL import ImageDraw
    S=3; im=Image.new('RGB',((X1-X0)*S,(Y1-Y0)*S),(238,215,150)); d=ImageDraw.Draw(im)
    q=lambda p:[((x-X0)*S,(y-Y0)*S) for x,y in p]
    for p in getattr(F,'geoms',[F]):
        d.polygon(q(p.exterior.coords),fill=(250,240,210),outline=(60,30,0),width=3)
        for i in p.interiors: d.polygon(q(i.coords),fill=(238,215,150),outline=(60,30,0),width=3)
    for g_ in W:
        for r in [g_.exterior,*g_.interiors]: d.line(q(r.coords),fill=(0,170,60))
    for lev,l in inner: d.line(q(l.coords),fill=(220,0,0),width=3)
    for p in pits: d.line(q(p.exterior.coords),fill=(0,0,255),width=3)
    im.save(R/'scratch/make.png')
    for n,(a,b_,c,e) in dict(nw=(690,760,1080,1160),ne=(1030,490,1410,900),mid=(860,860,1260,1260),s=(860,1160,1410,1500),sw=(640,1120,960,1420)).items():
        im.crop(((a-X0)*S,(b_-Y0)*S,(c-X0)*S,(e-Y0)*S)).save(R/f'scratch/make-{n}.png')

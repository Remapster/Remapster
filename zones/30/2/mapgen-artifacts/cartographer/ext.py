import sys,json;sys.path.insert(0,'.')
import numpy as np, scipy.ndimage as nd, shapely
from shapely import geometry as G
import measure as m
def smooth(mask,k,s): return nd.gaussian_filter(mask.astype(float),s*k)>.5
def disk(r):
    y,x=np.mgrid[-r:r+1,-r:r+1];return x*x+y*y<=r*r
def comp(mask,pt):
    l,n=nd.label(mask);v=l[pt]
    if not v:
        d,i=nd.distance_transform_edt(~mask,return_indices=True);v=l[i[0][pt],i[1][pt]]
    return l==v
def poly(mask,k,o,tol,minhole=30,minarea=60):
    g=m.mask_polygon(mask,k,o)
    ps=[p for p in getattr(g,'geoms',[g]) if p.area>minarea]
    out=[]
    for p in ps:
        # smooth the pixel stairs, then simplify
        p=p.simplify(.4).simplify(tol)
        out.append(G.Polygon(p.exterior,[r for r in p.interiors if G.Polygon(r).area>minhole]))
    return out
isl={'F-10':(556+200,1236),'D-9':(556,1146),'K-11':(1388,1389),'L-9':(1587,1108),'I-11':(1168,1392),'H-10':(1040,1295),'L-11':(1614,1392),'G-11':(880,1392),'E-9':(685,1136),'K-10':(1476,1325),'C-8':(450,980),'L-10':(1602,1246),'E-8':(605,1025),'F-9':(804,1182),'J-11':(1247,1437),'J-10':(1280,1343)}
res={}
for n,(u,v) in isl.items():
    b=(u-130,v-90,u+130,v+90)
    f,k,o=m.heights('islands',*b)
    c=(int((v-o[1])*k),int((u-o[0])*k))
    lv=np.nanmedian(f[c[0]-20:c[0]+20,c[1]-20:c[1]+20])
    if n=='F-10': lv=-20
    a=np.isfinite(f)&(f-lv>-45)&(f-lv<(28 if n=='F-10' else 18))
    a=nd.binary_fill_holes(nd.binary_closing(a,disk(2)))
    r=int(4*k); e=nd.distance_transform_edt(a)>r
    s=comp(e,c); s=(nd.distance_transform_edt(~s)<=r+1)&a
    s=smooth(s,k,1.6); s=comp(s,c)
    p=max(poly(s,k,o,1.2),key=lambda p:p.area)
    res[n]=p; print(n,'level %.1f'%lv,'area px',round(p.area),'pts',len(p.exterior.coords),[round(x) for x in p.bounds])
# central
B=(820,720,1620,1300)
f,k,o=m.heights('islands',*B)
def at(u,v): return (int((v-o[1])*k),int((u-o[0])*k))
ok=np.isfinite(f)
low=ok&(f>-22)&(f<3.5)
yel=ok&(f>-5)&(f<3.5)
yel=nd.binary_opening(yel,disk(3))
lab,n=nd.label(yel)
sizes=nd.sum(yel,lab,range(1,n+1))
for i in np.argsort(-sizes)[:14]:
    ys,xs=np.nonzero(lab==i+1);print('yellow',round(sizes[i][path]),[round(x) for x in (xs.min()/k+o[0],ys.min()/k+o[1],xs.max()/k+o[0],ys.max()/k+o[1])],'pt',xs[0]/k+o[0],ys[0]/k+o[1])
np.savez_compressed('scratch/c.npz',f=f)
import pickle;pickle.dump(res,open('scratch/isl.pkl','wb'))
# steepness just above the foot: least rise within 2.5 yalm outward
g=np.where(ok,f,-99)
mx=nd.maximum_filter(g,size=9);edge=yel&~nd.binary_erosion(yel)&(mx>3.5)
print('rise within 1.25 yalm of the foot: percentiles',np.percentile((mx-g)[edge],[1,5,25,50]))

# r0 2026-12-29b: Parradamo Tor anew: field -> smooth contour -> few points on quarter px
import sys,re,json,os;sys.path[:0]=['.','scratch']
import numpy as np,shapely,contourpy
from newmask import *
from shapely.ops import unary_union
Z=4;K=k*Z
polys=lambda G:[p for p in getattr(G,'geoms',[G]) if p.geom_type=='Polygon' and p.area>0]
# how far under the limit a spot is; the limit is 50, and up to 62 on a ledge clearly flatter than the faces on both sides
lim=np.clip(np.minimum(up,dn)-10,50,62);phi=np.clip(s-lim,-12,12);phi[~fin]=12
CR=box(1284,1058,1342,1148)      # the cracks: their bottom is no floor
TOP=(h>11)&(X>1282)&(X<1344)&(Y>1056)&(Y<1150)
low=(X>1282)&(X<1344)&(Y>1056)&(Y<1150)&(h<nd.maximum_filter(np.where(fin,h,-99),41)-4);phi[low&(phi<0)]=12
A=phi<0
# small steps: a steep strip whose floor above and below lie 1 yalm apart or less is walked over
def steps(A,reach=6):
    hu=np.full(f.shape,np.nan);hd=hu.copy();du=np.full(f.shape,99.);dd=du.copy()
    for r in range(1,reach+1):
        for sg,hh,d in((1,hu,du),(-1,hd,dd)):
            a=np.clip(np.round(yy+sg*uy*r).astype(int),0,f.shape[0]-1);c=np.clip(np.round(xx+sg*ux*r).astype(int),0,f.shape[1]-1)
            hit=A[a,c]&np.isnan(hh);hh[hit]=h[a,c][hit];d[hit]=r
    return ~A&fin&(du+dd<=reach+1)&(np.abs(hu-hd)<=1.0)
st=steps(A);phi[st]=-8
# holes of a few pixels in a ledge are plants
l,n=nd.label(phi>=0);ar=np.bincount(l.ravel());phi[(phi>=0)&(ar[l]<14)]=-6
F=nd.zoom(phi,Z,order=1,mode='nearest',grid_mode=True);F=nd.gaussian_filter(F,.75*Z)
# upright faces with no width of their own: two ledges one over the other stay apart by .4 px
hh=np.where(fin,h,np.nan);jv=np.zeros(F.shape,bool)
for ax in(0,1):
    q=np.argwhere(np.abs(np.diff(hh,axis=ax))>1.8)
    for r,c in q:
        if ax==0: jv[(r+1)*Z-1:(r+1)*Z+1,c*Z:(c+1)*Z]=1
        else: jv[r*Z:(r+1)*Z,(c+1)*Z-1:(c+1)*Z+1]=1
l,n=nd.label(jv,np.ones((3,3)));ar=np.bincount(l.ravel());jv&=ar[l]>=5*2*Z
dj=nd.gaussian_filter(nd.distance_transform_edt(~jv)/K,.25*K)-.13
F=np.maximum(F,np.clip((.2-dj)*40,-12,12))
H=nd.zoom(np.where(fin,h,-60),Z,order=0,grid_mode=True,mode='nearest')
fy,fx=np.mgrid[0:F.shape[0],0:F.shape[1]];FX,FY=o[0]+(fx+.5)/K,o[1]+(fy+.5)/K
J=json.load(open('scratch/myjoins.json')) if os.path.exists('scratch/myjoins.json') else {}
def poly_of(F):
    F=F.copy();F[[0,-1]]=1;F[:,[0,-1]]=1
    c=contourpy.contour_generator(FX[0],FY[:,0],-F,fill_type='OuterOffset').filled(0,1e9);out=[]
    for pt,of in zip(*c): 
        r=[pt[a:b] for a,b in zip(of[:-1],of[1:])];out.append(shapely.make_valid(Polygon(r[0],r[1:])))
    return unary_union(out)
raw=poly_of(F)
if __name__=='__main__':
    shapely.to_wkb(raw);open('scratch/raw.wkb','wb').write(shapely.to_wkb(raw));print(len(polys(raw)),round(raw.area))

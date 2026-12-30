# narrow links between the plain and the Tor's floor, on a half-size grid
import sys;sys.path[:0]=['.','scratch']
import make;from make import *
W=G[::2,::2]<0;x,y=FX[::2,::2],FY[::2,::2];kk=K/2
W[[0,-1]]=0;W[:,[0,-1]]=0
core=shapely.contains_xy(hole.buffer(1.5),x,y)==0;inn=shapely.contains_xy(hole.buffer(-.9),x,y)
for it in range(40):
    D=nd.distance_transform_edt(W)/kk*2
    # widest way: raise the width until plain and Tor part
    lo,hi=0,3;lab=lambda t:nd.label(D>t)[0]
    def linked(t):
        l=lab(t);a=np.intersect1d(np.unique(l[core&(l>0)]),np.unique(l[inn&(l>0)]));return l,a
    if not len(linked(.12)[1]):break
    lo=.12
    for _ in range(7):
        m=(lo+hi)/2
        if len(linked(m)[1]):lo=m
        else:hi=m
    l,a=linked(lo);l2=lab(hi);q=np.isin(l,a[:1])&(l2==0)&(D>lo)&(nd.maximum_filter(np.where(core,0,1),1)==1)
    A=np.isin(l2,np.unique(l2[(l==a[0])&core]))&(l2>0);B=np.isin(l2,np.unique(l2[(l==a[0])&inn]))&(l2>0)&~A
    s_=nd.distance_transform_edt(~A)+nd.distance_transform_edt(~B);s_[~(D>lo)]=1e9;i=np.unravel_index(np.argmin(s_+ (l!=a[0])*1e6),s_.shape)
    print(it,'(%.1f,%.1f)'%(x[i],y[i]),'wide %.2f'%hi,'h',[round(float(H[int(i[0]*2+dy*K),int(i[1]*2+dx*K)]),1) for dx,dy in((-1,0),(-.5,0),(0,0),(.5,0),(1,0),(0,-1),(0,-.5),(0,.5),(0,1))],flush=True)
    W&=(x-x[i])**2+(y-y[i])**2>(hi/2+.2)**2

import sys; sys.path.insert(0,'.')
import numpy as np, measure
from scipy.ndimage import median_filter
f,k,_=measure.heights('land',300,480,1730,1860)
print(f.shape,k)
s=round(0.8*k)  # 1 yalm
g=f[s//2::s,s//2::s]; px=s/k
H,W=g.shape
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
idx=np.arange(H*W).reshape(H,W)
isl={'H-9/b2':(870,1120),'G-12/d1':(960,1500),'J-10/b3':(1250,1300),'G-7/a2':(800,900),'F-4/a3':(770,530),'H-9/b3':(1000,1200),'H-7/d2':(1088,895),'G-12/b1':(880,1490),'D-12/c4':(530,1580),'M-7/c2':(1670,920),'high N':(700,760),'high H-10':(1030,1290)}
for lim in (0.75,1.0,1.25,1.5,2.0,3.0):
    a=[];b=[]
    for (A,B,IA,IB) in ((g[:,:-1],g[:,1:],idx[:,:-1],idx[:,1:]),(g[:-1],g[1:],idx[:-1],idx[1:])):
        m=np.abs(A-B)<=lim
        a.append(IA[m]);b.append(IB[m])
    a=np.concatenate(a);b=np.concatenate(b)
    n,l=connected_components(coo_matrix((np.ones(len(a)),(a,b)),shape=(H*W,H*W)),directed=False)
    l=l.reshape(H,W)
    at=lambda x,y:l[int((y-480)/px),int((x-300)/px)]
    main=at(1424,880)
    print(lim,{n_:bool(at(*p)==main) for n_,p in isl.items()}, 'share of ground joined',round(float((l==main)[~np.isnan(g)].mean()),3))

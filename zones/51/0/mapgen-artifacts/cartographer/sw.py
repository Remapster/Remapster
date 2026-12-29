import numpy as np
from scipy import ndimage as nd
from collections import deque
r=np.load('scratch/rng.npy'); X0,Y0=320,250; b=(slice((1400-Y0)*4,(1840-Y0)*4),slice((480-X0)*4,(900-X0)*4))
a=r[b]
def px(x,y): return (y-1400)*4,(x-480)*4
for lim in (1.1,1.3,1.5,1.8,2.1):
    fr=(a<lim)&(a>=0); dt=nd.distance_transform_edt(fr)*1.25/4
    for t in (2,1.4,1,.7,.45,.3,.01):
        l,_=nd.label(dt>=t,np.ones((3,3)) if t<.02 else None)
        if l[px(700,1660)] and l[px(700,1660)]==l[px(850,1560)]: break
    else: print(lim,'no way'); continue
    m=l==l[px(700,1660)]; S,T=px(700,1660),px(850,1560); prev={S:None}; q=deque([S])
    while q:
        p=q.popleft()
        if p==T: break
        for d in ((0,1),(1,0),(0,-1),(-1,0)):
            n=(p[0]+d[0],p[1]+d[1])
            if 0<=n[0]<m.shape[0] and 0<=n[1]<m.shape[1] and m[n] and n not in prev: prev[n]=p; q.append(n)
    P=[];p=T
    while p: P.append((480+p[1]/4,1400+p[0]/4,round(float(dt[p]),2))); p=prev[p]
    print(lim,'clear',t,'narrowest',min(P,key=lambda v:v[2]),'path',[(round(x),round(y)) for x,y,_ in P[::60]])

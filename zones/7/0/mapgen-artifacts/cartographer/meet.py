# where the new trace joins a ledge to the plain, or a ledge to another: narrowest spot of each way, one after another
import sys,heapq;sys.path[:0]=['.','scratch']
from build import *
W=F<0;W[[0,-1]]=0;W[:,[0,-1]]=0
P=dict(shapes('scratch/prev.svg','floor-200'))['floor-200'];hole=Polygon(max((Polygon(r) for r in P.interiors),key=lambda z:z.area).exterior)
core=W&~shapely.contains_xy(hole.buffer(1.2),FX,FY)
T=shapes('scratch/prev.svg','floor-(30[2-9]|3[1-9]|4)');T=[(i,p.buffer(-.1)) for i,p in T if p.within(hole.buffer(3))]
tc=np.zeros(W.shape,int)
for j,(i,p) in enumerate(T,1):tc[shapely.contains_xy(p,FX,FY)&W&shapely.contains_xy(hole.buffer(-.7),FX,FY)]=j
out=[]
for it in range(60):
    D=nd.distance_transform_edt(W);l,n=nd.label(W);pl=np.unique(l[core&W]);hit=(tc>0)&np.isin(l,pl)&(l>0)
    if not hit.any():break
    # maximin from the plain's core
    ys,xs=np.nonzero(hit);t=(ys[0],xs[0]);best=np.zeros(W.shape);pr={};Q=[]
    c=l[t];src=core&(l==c)&~nd.binary_erosion(core&(l==c));
    for y,x in np.argwhere(src):best[y,x]=1e9;Q.append((-1e9,y,x))
    heapq.heapify(Q);tm=hit&(l==c);end=None
    while Q:
        b,y,x=heapq.heappop(Q)
        if tm[y,x]:end=(y,x);break
        for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
            v,u=y+dy,x+dx
            if W[v,u]:
                e=min(-b,D[v,u])
                if e>best[v,u]:best[v,u]=e;pr[v,u]=(y,x);heapq.heappush(Q,(-e,v,u))
    if end is None:break
    r=[end]
    while r[-1] in pr:r.append(pr[r[-1]])
    q=min(r,key=lambda p:D[p]);w=2*D[q]/K;pt=(round(float(FX[q]),2),round(float(FY[q]),2));hs=[round(float(H[p]),1) for p in r[::max(1,len(r)//10)]][::-1]
    print(it,pt,'wide %.2f'%w,T[tc[end]-1][0],'end',(round(float(FX[end]),1),round(float(FY[end]),1)),hs,flush=True);out.append(pt)
    W&=(FX-pt[0])**2+(FY-pt[1])**2>(max(w/2+.12,.3))**2

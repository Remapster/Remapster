import numpy as np, heapq
from scipy import ndimage as nd
z=np.load('scratch/base.npz'); h,ok=z['h'],z['ok']; X0,Y0=320,480
# rise over about 1 yalm: smooth 0.6 px; take each pixel's worst slope in a 1.25 yalm wide body
s=np.load('scratch/s.npy'); s=np.where(ok,s,9); 
b=nd.maximum_filter(s,3)[::2,::2]     # body about 1 yalm wide
T=nd.gaussian_filter((np.asarray(__import__('PIL.Image',fromlist=['x']).open('scratch/tree.png'))/255.),2)
def mini(a,c,tw=0,box=None):
    H,W=b.shape; A=((a[1]-Y0)*2,(a[0]-X0)*2); C=((c[1]-Y0)*2,(c[0]-X0)*2)
    best={A:0}; pq=[(0,0,A,None)]; par={}
    while pq:
        m,l,p,q=heapq.heappop(pq)
        if p in par: continue
        par[p]=q
        if p==C: break
        for dy in(-1,0,1):
            for dx in(-1,0,1):
                n=(p[0]+dy,p[1]+dx)
                if n in par or not(0<=n[0]<H and 0<=n[1]<W): continue
                v=max(m,round(float(b[n]+tw*T[n])*10)/10)
                heapq.heappush(pq,(v,l+1,n,p))
    path=[];p=C
    while p: path.append(p);p=par[p]
    k=max(path,key=lambda p:b[p]); t=[T[p] for p in path]
    print(a,'->',c,'steepest slope',round(float(b[k]),2),'at',(k[1]//2+X0,k[0]//2+Y0),'len px',len(path)//2,'tree cover max',round(max(t),2),'via',[(p[1]//2+X0,p[0]//2+Y0) for p in path[::max(1,len(path)//9)]])
if __name__=='__main__':
    mini((712,1625),(690,1690)); mini((838,1225),(845,1120)); mini((845,1120),(900,1100)); mini((845,1120),(850,1062)); mini((838,1225),(900,1100))
    mini((995,1580),(955,1613)); mini((900,1100),(922,1123)); mini((995,1580),(1025,1600)); mini((1000,1340),(560,1400)); mini((940,1578),(800,1540))

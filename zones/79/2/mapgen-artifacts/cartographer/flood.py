# which basins join over ground no steeper than T degrees (light smoothing), and where the easiest crossing lies
import numpy as np,heapq
from PIL import Image
from scipy import ndimage as nd
g=np.load('scratch/g.npy')
gy,gx=np.gradient(g,1/3.2); sl=np.degrees(np.arctan(np.hypot(gx,gy))); sl=np.where(np.isnan(sl),90,sl)
S={'F6top':(830,798),'F6mid':(815,850),'F6low':(845,895),'H8':(965,1090),'H9':(940,1150),'G10':(880,1215),'Wpit':(800,1150),'G10s':(860,1305),'I9e':(1060,1200),'bowl':(1022,1248),'I9ring':(1180,1115),'corr':(1168,1170),'southlow':(860,1340),'upl':(1010,1110),'pitN':(975,1135)}
idx=lambda p:(int((p[1]-704)*4),int((p[0]-704)*4))
def way(a,b):
    s,t=idx(S[a]),idx(S[b]); best={s:0};prev={};q=[(0,s)]
    sub=sl
    while q:
        c,u=heapq.heappop(q)
        if u==t: break
        if c>best[u]: continue
        for d in((1,0),(-1,0),(0,1),(0,-1)):
            v=(u[0]+d[0],u[1]+d[1])
            if 0<=v[0]<sl.shape[0] and 0<=v[1]<sl.shape[1]:
                n=max(c,sl[v])
                if n<best.get(v,99): best[v]=n;prev[v]=u;heapq.heappush(q,(n,v))
    m=0;w=None
    if t not in best: return print(a,b,'none')
    u=t
    while u!=s:
        if sl[u]>m:m=sl[u];w=u
        u=prev[u]
    print(f'{a:7}{b:9}{m:5.1f} deg at {w[1]/4+704:.0f},{w[0]/4+704:.0f}')
for a,b in [('F6top','F6mid'),('F6mid','F6low'),('H8','H9'),('H9','G10'),('H9','upl'),('H8','upl'),('upl','I9e'),('G10','Wpit'),('G10','G10s'),('G10s','southlow'),('I9e','bowl'),('I9e','corr'),('corr','I9ring'),('H9','pitN')]: way(a,b)

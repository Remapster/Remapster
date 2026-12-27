from PIL import Image
import numpy as np,re
from scipy.ndimage import median_filter
a=np.array(Image.open('views/cave-depth-115-132.5-265.png').convert('RGB')).astype(float)[34:34+2120,34:34+2120]
sat=np.abs(a[...,0]-a[...,2])
R=a[...,0]; B=a[...,2]
bg=(sat<4)&(R>190)
H=np.interp(R,[26,39,165],[-39.5,-36.75,-8.3]); H=np.where(R>165,-8.3+(R-165)*20/90,H)
H[bg]=np.nan
# coarse grid of 0.5 m.u.: median
n=530; C=np.full((n,n),np.nan)
for i in range(n):
  for j in range(n):
    b=H[i*4:i*4+4,j*4:j*4+4]
    if np.isfinite(b).sum()>8: C[i,j]=np.nanmedian(b)
F=np.where(np.isfinite(C),C,-99)
# true floor: drop outliers against local low quantile
from scipy.ndimage import generic_filter
def lq(w):
    w=w[w>-90]; return np.quantile(w,.3) if len(w) else -99
L=generic_filter(F,lq,size=9)
true=np.where((F>-90)&(F<L+2.5),F,-99)
np.save('scratch/true.npy',true)
P=[]
for l in open('scratch/full/extract-floors-3b70a0b4.txt'):
    m=re.match(r'walkable\.([12])\.(\w+) \| \d \| (\d+) \| \[(.*?)\] \| \[(.*?)\] \| ([\d.]+)',l)
    if m:
        h=eval('['+m[4]+']');b=eval('['+m[5]+']');P.append((h,b,float(m[6]),m[2]))
print(len(P))
def fl(b,pad=0):
    x0,y0,x1,y1=[int(np.floor(q)) for q in((b[0]-115)*2,(b[1]-132.5)*2,(b[2]-115)*2,(b[3]-132.5)*2)]
    return true[max(y0,0):y1+1,max(x0,0):x1+1]
gap=[(p[0][0]-fl(p[1]).max()) for p in P]
print(sorted([round(x,1) for x in gap])[:40])
for g,p in sorted(zip(gap,P))[:15]:print(round(g,1),p)
left=set(range(len(P)));ops=[]
while left:
    best=None
    for s in left:
        for T0 in {P[s][0][0]}:
            T=T0-.2;b=list(P[s][1]);got={s}
            while True:
                cand=[]
                for k in left-got:
                    if P[k][0][0]<T: continue
                    q=P[k][1];nb=[min(b[0],q[0]),min(b[1],q[1]),max(b[2],q[2]),max(b[3],q[3])]
                    if fl(nb).max()<=T-1.5: cand.append(((nb[2]-nb[0])*(nb[3]-nb[1]),k,nb))
                if not cand: break
                _,k,b=min(cand);got.add(k)
                got|={k for k in left if P[k][0][0]>=T and P[k][1][0]>=b[0] and P[k][1][1]>=b[1] and P[k][1][2]<=b[2] and P[k][1][3]<=b[3]}
            if best is None or len(got)>len(best[0]): best=(got,b,T)
    got,b,T=best;left-=got;ops.append((b,T))
    print(len(got),[round(x,1) for x in b],round(T,1),'floor max',round(fl(b).max(),1),'area',round(sum(P[k][2] for k in got)))

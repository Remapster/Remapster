import sys; sys.path.insert(0,'.')
import measure as m, numpy as np
from scipy import ndimage as nd
f,k,o=m.heights('forest',856,930,1190,1212); s=m.px_per_yalm()
print(f.shape,k,s)
nan=~np.isfinite(f); g=np.where(nan,99,f)
g=nd.median_filter(g,3)
for n in (1,2,3):
  d=2*n/k/s
  gx=np.abs(np.roll(g,-n,1)-np.roll(g,n,1))/d; gy=np.abs(np.roll(g,-n,0)-np.roll(g,n,0))/d
  sl=np.degrees(np.arctan(np.hypot(gx,gy)))
  for t in (38,42,45,48,50,55):
    ok=(sl<=t)&~nan
    lab,_=nd.label(ok)
    r,c=int((1140-o[1])*k),int((920-o[0])*k)
    seeds=[(1140,920),(1140,1020),(1040,1110),(975,1130)]
    ls={lab[int((v-o[1])*k),int((u-o[0])*k)] for v,u in seeds}-{0}
    R=np.isin(lab,list(ls)); H=R&(f>6)
    a=H.sum()/(k*s)**2
    q=''
    L,cnt=nd.label(H)
    if cnt:
      sz=nd.sum(H,L,range(1,cnt+1)); 
      q=[(int(z/(k*s)**2),tuple(int(x/k+oo) for x,oo in zip(nd.center_of_mass(L==i+1)[::-1],o))) for i,z in enumerate(sz) if z/(k*s)**2>30]
    print(n,t,'seeds',len(ls),'high yalm2',round(a),q)

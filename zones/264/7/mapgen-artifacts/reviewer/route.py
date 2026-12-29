import sys; sys.path.insert(0,'.')
import measure as m, numpy as np
from scipy import ndimage as nd
sys.path.insert(0,"scratch"); from rt import rt
f,k,o=m.heights('forest',856,930,1190,1212); s=m.px_per_yalm(); K=k*s
nan=~np.isfinite(f); g=nd.median_filter(np.where(nan,99,f),3)
n=2; d=2*n/K
sl=np.degrees(np.arctan(np.hypot((np.roll(g,-n,1)-np.roll(g,n,1))/d,(np.roll(g,-n,0)-np.roll(g,n,0))/d)))
st=(int((1140-o[1])*k),int((920-o[0])*k))
T={'west':(912,1151),'midwest':(982,1066),'mid':(1073,1082),'north':(1067,959),'east':(1132,1083)}
for t in (40,42,45,50):
  ok=(sl<=t)&~nan; dist=nd.distance_transform_edt(ok)/K
  for w in (0,.3,.5,.8,1.2):
    lab,_=nd.label(dist>w); 
    res=[]
    for nme,(u,v) in T.items():
      L=lab[st]; R=(lab==L)&(f>6) if L else np.zeros_like(ok)
      r,c=int((v-o[1])*k),int((u-o[0])*k); rr=40
      if R[r-rr:r+rr,c-rr:c+rr].sum()>200: res.append(nme)
    print('slope',t,'half width >',w,res)
for t in (45,):
  ok=(sl<=t)&~nan; dist=nd.distance_transform_edt(ok)/K
  cost=np.where(ok,1+3/np.maximum(dist,.1),1e5)
  for nme,(u,v) in T.items():
    r,c=int((v-o[1])*k),int((u-o[0])*k)
    cand=np.argwhere((f>7)&ok&(dist>1)); e=tuple(cand[((cand-[r,c])**2).sum(1).argmin()])
    p,_=rt(cost,st,e)
    h=[g[q] for q in p]; i=[j for j in range(len(p)) if h[j]>3][:1]
    print(nme,'end',e, 'climbs')
    for j in range(max(0,i[0]-24),min(len(p),i[0]+24),4) if i else []: q=p[j]; print('  px',q[1]/k+o[0],q[0]/k+o[1],'h',round(h[j],1),'slope',round(sl[q]),'halfwidth',round(dist[q],2))

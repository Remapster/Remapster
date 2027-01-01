import numpy as np
from PIL import Image
im=np.array(Image.open('heightmap.L0.webp')).astype(float)
S=10.551+32.5
h=im[...,0]/255*S-32.5; h[im[...,3]<128]=np.nan
# local floor = median in 32 px(map) window sampled; high = nan or >floor+1.5
from collections import deque
H,W=h.shape
y0,y1,x0,x1=340,3040,1380,2420
sub=h[y0:y1,x0:x1]
import math
# local floor by block low percentile
B=40
fl=np.full(sub.shape,np.nan)
for i in range(0,sub.shape[0],8):
  for j in range(0,sub.shape[1],8):
    w=sub[max(0,i-B):i+B,max(0,j-B):j+B]; w=w[~np.isnan(w)]
    if len(w)>200: fl[i:i+8,j:j+8]=np.percentile(w,35)
for T in (0.8,1.2):
  print("T",T)
  m=np.isnan(sub)|(sub>fl+T)
  seen=np.zeros(m.shape,bool)
  for i,j in zip(*np.nonzero(m)):
    if seen[i,j]: continue
    q=deque([(i,j)]);seen[i,j]=1;c=[];big=False
    while q:
      a,b=q.popleft();c.append((a,b))
      for d,e in((1,0),(-1,0),(0,1),(0,-1),(1,1),(1,-1),(-1,1),(-1,-1)):
        k,l=a+d,b+e
        if 0<=k<m.shape[0] and 0<=l<m.shape[1] and m[k,l] and not seen[k,l]: seen[k,l]=1;q.append((k,l))
        
    c=np.array(c)
    if 60<len(c)<6000:
      yy=(c[:,0]+y0)/2;xx=(c[:,1]+x0)/2
      v=sub[c[:,0],c[:,1]]; n=np.isnan(v).sum()
      print(f"({xx.mean():.0f},{yy.mean():.0f}) {np.ptp(xx):.0f}x{np.ptp(yy):.0f} px area {len(c)/4:.0f} nan {n/4:.0f} top {np.nanmax(v) if n<len(v) else float('nan'):.1f} floor {np.nanmedian(fl[c[:,0],c[:,1]]):.1f}")

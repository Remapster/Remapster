import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt as edt
a=np.array(Image.open('views/map-1170-840-1290-960-x8.png').convert('RGB')).astype(int)
line=(a.sum(2)<200)
let=(abs(a-np.array([178,152,125])).max(2)<14)
let[:36*8]=0; let[90*8:]=0; let[:,:9*8]=0; let[:,92*8:]=0
# keep off shadow pixels: letters only inside hilltop
from scipy.ndimage import label
l,n=label(let); s=np.bincount(l.ravel()); keep=np.isin(l,[i for i in range(1,n+1) if s[i]>300]); 
D=edt(~line)/8
ys,xs=np.nonzero(keep); print('bbox',1170+xs.min()/8,1170+xs.max()/8,840+ys.min()/8,840+ys.max()/8,'now',D[ys,xs].min())
top=ys<72*8-28*0
r=[]
for dy in range(-8,12):
  for dx in range(-8,6):
    r.append((D[np.clip(ys+dy*8,0,959),np.clip(xs+dx*8,0,959)].min(),dx,dy))
print(sorted(r)[::-1][:8])
for nm,m in (('Zegham',ys<66*8),('Hill',ys>=68*8)):
  r=[(D[ys[m]+dy*8,xs[m]+dx*8].min(),dx,dy) for dy in range(-6,7) for dx in range(-6,7)]
  print(nm,[x for x in r if x[1:]==(0,0)],sorted(r)[::-1][:5])

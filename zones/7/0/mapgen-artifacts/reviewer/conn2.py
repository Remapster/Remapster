import numpy as np
from scipy import ndimage as nd
z=np.load('scratch/m.npz'); w=np.load('scratch/w.npy'); acc,t=z['acc'],z['t']
fr=nd.binary_erosion(acc&~t,iterations=5); seen=[]   # ways that look open (ink 1.5px each side)
for y in range(780,1325,10):
  for x in range(560,1520,10):
    if 835<x<1095 or (1250<x<1378 and 1026<y<1180): continue
    R=13; sl=np.s_[max(0,int((y-R-760)*4)):int((y+R-760)*4),max(0,int((x-R-540)*4)):int((x+R-540)*4)]
    G,n=nd.label(w[sl]&acc[sl]); F,m=nd.label(fr[sl])
    for k in range(1,m+1):
        a=[q for q in np.unique(G[F==k]) if q and ((F==k)&(G==q)).sum()>200]
        if len(a)>1: seen.append((x,y,len(a)))
print(len(seen),seen)

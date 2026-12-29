import numpy as np
from scipy import ndimage as nd
z=np.load('scratch/m.npz'); w=np.load('scratch/w.npy'); acc,t,h=z['acc'],z['t'],z['h']; hh=np.where(z['al'],h,60)
# data ground floor that is walkable & low, vs drawn free: where do two drawn-separated free points join in the data within window
r=z['r']; g=w&(r<2.0); fr=nd.binary_erosion(acc&~t,iterations=2)
ys0=range(780,1325,12); seen=[]
for y in ys0:
  for x in range(560,1520,12):
    if 835<x<1095: continue
    if 1250<x<1378 and 1026<y<1180: continue
    R=14; sl=np.s_[max(0,int((y-R-760)*4)):int((y+R-760)*4),max(0,int((x-R-540)*4)):int((x+R-540)*4)]
    G,n=nd.label(nd.binary_erosion(g[sl],iterations=2)); F,m=nd.label(fr[sl])
    for k in range(1,n+1):
        a=np.unique(F[(G==k)]); a=[q for q in a if q and ((G==k)&(F==q)).sum()>120]
        if len(a)>1: seen.append((x,y,len(a)))
print(len(seen),seen)

# cliff ink with less than 1 yalm between the ground on its two sides
import numpy as np
from scipy import ndimage as nd
t=np.load('scratch/t2.npz');ink=t['ink'];h=t['h'];S=20
hf=np.where(np.isnan(h),np.nanmedian(h),h);bad=np.isnan(h)
k=9 # 0.25 px cells: +-1 px
R=nd.maximum_filter(np.where(bad,99,h),k)-nd.minimum_filter(np.where(bad,-99,h),k)
r=np.kron(R,np.ones((5,5)))
m=ink&(r<1.0);L,n=nd.label(nd.binary_dilation(m,iterations=4))
o=nd.find_objects(L)
q=sorted([((m&(L==i+1))[s].sum()/400,round((s[1].start+s[1].stop)/2/S+1240,1),round((s[0].start+s[0].stop)/2/S+1016,1),round(r[s][m[s]].mean(),2)) for i,s in enumerate(o)],reverse=True)
print('ink',ink.sum()/400,'low',m.sum()/400);print(q[:25])

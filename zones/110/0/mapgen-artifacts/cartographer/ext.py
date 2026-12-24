import sys,json,os
sys.path.insert(0,'.')
import numpy as np, measure as M
from scipy import ndimage as nd
from PIL import Image
U0,V0,U1,V1=400,280,1700,1900
f,k,o=M.heights('field',U0,V0,U1,V1)
print(f.shape,k,o)
nanm=~np.isfinite(f)
g=np.where(nanm,150,f)
# median down to 2 per px
g=g[::2,::2];nm=nanm[::2,::2]
op=nd.grey_opening(g,size=(11,11))
thin=(g-op)>1.5
s=nd.gaussian_filter(op,1.6)
gy,gx=np.gradient(s); sl=np.hypot(gx,gy)*2*0.8   # per yalm
np.savez_compressed('scratch/h.npz',g=g.astype('f4'),op=op.astype('f4'),sl=sl.astype('f4'),nm=nm)
r=np.clip(sl/1.2,0,1)*255
im=np.dstack([r,np.where((sl>.25)&(sl<.5),200,r),np.where(thin,255,r)]).astype('u1')
Image.fromarray(im).resize((1300,1620)).save('scratch/slope.png')

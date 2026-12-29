import sys; sys.path.insert(0,'.')
import numpy as np, measure
from PIL import Image
from scipy import ndimage as nd
r=measure.heights('land',320,250,1760,1840)
h=r[0] if isinstance(r,tuple) else r
h=np.array(h,float); print(h.shape,np.nanmin(h),np.nanmax(h))
s=h.shape[1]//1440
H=h[:h.shape[0]//s*s,:h.shape[1]//s*s]
ok=np.isfinite(H)
H0=np.where(ok,H,0); w=nd.gaussian_filter(ok.astype(float),3); g=nd.gaussian_filter(H0,3)/np.maximum(w,1e-6)
gy,gx=np.gradient(g); sl=np.hypot(gx,gy)*s*0.8   # yalm per yalm
sl[~ok]=np.nan
sl=sl[::s//1,::s//1] if False else sl.reshape(1590,s,1440,s).mean((1,3)) 
g1=np.where(ok,g,np.nan)[s//2::s,s//2::s]
np.save('scratch/slope.npy',sl); np.save('scratch/h.npy',g1)
v=np.nan_to_num(np.clip(sl/1.2,0,1)*255,nan=128).astype('uint8')
rgb=np.dstack([v,v,v]); rgb[~np.isfinite(sl)]=[60,60,130]
im=Image.fromarray(rgb); im.save('scratch/slope.png')
im.crop((0,0,1440,800)).save('scratch/slopeN.png'); im.crop((0,700,1440,1590)).save('scratch/slopeS.png')
print(np.nanpercentile(sl,[10,30,50,70,80,90,95,99]))

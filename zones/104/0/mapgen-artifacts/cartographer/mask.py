import sys,json;sys.path.insert(0,'.')
import numpy as np, measure as M
from scipy import ndimage as nd
from PIL import Image
f,k,o=M.heights('forest',400,440,1680,1660)
f=f[:4880,:5120]
nan=~np.isfinite(f)
g=f.reshape(1220,4,1280,4).transpose(0,2,1,3).reshape(1220,1280,16)
nf=nan.reshape(1220,4,1280,4).transpose(0,2,1,3).reshape(1220,1280,16).mean(-1)
with np.errstate(all='ignore'): h=np.nanmedian(g,-1)
bad=nf>0.5
idx=nd.distance_transform_edt(bad,return_distances=False,return_indices=True)
hh=h[tuple(idx)]
s=nd.gaussian_filter(hh,0.8)
gy,gx=np.gradient(s); sl=np.hypot(gx,gy)*0.8   # yalm per yalm
np.savez('scratch/h.npz',h=np.where(bad,np.nan,hh),sl=sl)
im=np.zeros((1220,1280,3),np.uint8)
v=np.clip((hh+12)/40,0,1)
im[...,0]=v*255; im[...,1]=np.clip(sl/1.2,0,1)*255; im[...,2]=120
im[bad]=255
Image.fromarray(im).save('scratch/slope.png')
seed=(1049-440,1105-400)
for S in (0.5,0.7,0.9,1.1):
  m=(sl<S)&~bad; l,n=nd.label(m); print(S,(l==l[seed]).sum(), np.nanpercentile(hh[l==l[seed]],[0,1,5,25,50,75,95,99,100]).round(1))
m=(sl<0.8)&~bad; l,n=nd.label(m); c=l==l[seed]
im2=np.where(bad[...,None],255,np.stack([v*160+40]*3,-1).astype(np.uint8)); im2[c]=im2[c]//2+np.array([0,100,0],np.uint8)
Image.fromarray(im2.astype(np.uint8)).save('scratch/c.png')

import numpy as np
from PIL import Image
from scipy import ndimage as nd
d=np.load('scratch/d.npz');a=d['a'].astype(float);h=d['h']
b=nd.gaussian_filter(a,(5,5,0))
r=b[...,1]/np.maximum(b[...,0],1); lum=b.sum(2)
land=h>-0.0
path=(r<.76)&(h>0.6)&(lum>50)
path|=(a.min(2)>60)&(h>-.6)&False
out=np.zeros(h.shape+(3,),np.uint8); out[~np.isfinite(h)]=(255,255,255); out[h<=0]=(90,130,200); out[(h>0)]=(110,150,70); out[(h>0)&(h<6)]=(170,200,120); out[path]=(200,60,40)
Image.fromarray(out[::2,::2]).save('views/m2.png')

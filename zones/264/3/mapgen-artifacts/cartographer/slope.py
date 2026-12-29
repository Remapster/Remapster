from PIL import Image,ImageDraw
import numpy as np,re
im=Image.open('heightmap.weald.webp');print(im.size,im.mode)
a=np.array(im);print(a[1100*im.size[0]//2048,::200] if a.ndim==3 else 0)
s=im.size[0]/2048
g=a[...,0].astype(float)*65.8/255-13.25
al=a[...,3]>0 if a.shape[-1]==4 else g>-13
np.save('scratch/h.npy',np.where(al,g,np.nan))

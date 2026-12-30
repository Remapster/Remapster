# steepness of the ground in degrees at 1/3 px, trees filtered by an opening; F-6..J-11
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
im=np.asarray(Image.open('heightmap.mire.webp'))[2816:5632,2816:5184]
h=im[...,0]*.4098-42.95; ok=im[...,3]>0
hh=np.where(ok,h,999); hh=nd.percentile_filter(hh,30,size=5); 
hh[~ok]=np.nan
f=np.where(ok,hh,0); s=1.6
g=nd.gaussian_filter(f,s)/np.maximum(nd.gaussian_filter(ok.astype(float),s),1e-3)
gy,gx=np.gradient(g,1/3.2); sl=np.degrees(np.arctan(np.hypot(gx,gy))); sl[~ok]=0
np.save('scratch/g.npy',np.where(ok,g,np.nan))
v=np.clip(sl/60,0,1)
rgb=np.stack([v*255,np.where(sl>45,0,v*255),np.where(sl>45,0,v*200)],-1); rgb[~ok]=(90,110,160)
# game map overlay as faint
o=Image.fromarray(rgb.astype('uint8'))
o=o.resize((o.width*3//4,o.height*3//4)); o.save('scratch/slope.png'); print(o.size)

import json,numpy as np
from PIL import Image
from scipy import ndimage as nd
a=np.asarray(Image.open('heightmap.field.webp')); al=a[...,3]>0; h=a[...,0].astype('f4')*108.8/255-40.95
h=np.where(al,h,np.nan)[1900:7500,1900:6300]; al=al[1900:7500,1900:6300]
hf=np.where(al,h,0)
s=nd.gaussian_filter(hf,1.6)/np.maximum(nd.gaussian_filter(al.astype('f4'),1.6),.01)
gy,gx=np.gradient(s); g=np.hypot(gx,gy)*3.2   # yalm per yalm
g[~al]=0
g4=g[:5600,:4400].reshape(1400,4,1100,4).mean(axis=(1,3))
np.save('scratch/slope.npy',g4)
im=Image.fromarray(np.clip(g4*170,0,255).astype('u1')); im.save('scratch/slope.png')
im.crop((225,475,975,1225)).resize((1500,1500)).save('scratch/slope_crop.png')

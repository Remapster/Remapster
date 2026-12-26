import json,numpy as np,re
from PIL import Image,ImageDraw
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
a=np.array(Image.open('heightmap.field.webp').convert('RGBA'))
print(a[2600:2602,3600:3602])
ok=a[...,3]>0
h=a[...,0].astype(np.float32)
B=lambda x:x.reshape(2048,4,2048,4).mean((1,3))
w=B(ok.astype(np.float32)); H=B(h*ok)/np.maximum(w,1e-6)
H=-33.25+H*100.1/255
ok2=w>.5
s=1.2
W=nd.gaussian_filter(ok2.astype(float),s);S=nd.gaussian_filter(np.where(ok2,H,0),s)/np.maximum(W,1e-6)
gy,gx=np.gradient(S); g=np.hypot(gx,gy)*0.8
g[~ok2]=0
np.savez_compressed('scratch/h.npz',H=H,ok=ok2,g=g)
print(H[648,866],H[879,879],H[1440,1136])

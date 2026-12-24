# steep ground (yalm per yalm) as black, light = flat, colour = height; grid every 20 px; optional drawing lines
import sys,os
sys.path.insert(0,os.getcwd())
import numpy as np, measure, json
from PIL import Image, ImageDraw
u0,v0,u1,v1=map(int,sys.argv[1:5]); z=int(sys.argv[5]); out=sys.argv[6]
h=measure.heights('street',u0,v0,u1,v1)
h=np.asarray(h[0] if isinstance(h,tuple) else h,float)
from scipy.ndimage import gaussian_filter
f=np.where(np.isfinite(h),h,-5)
g=gaussian_filter(f,0.8)
gy,gx=np.gradient(g); s=np.hypot(gx,gy)*3.2
import colorsys
im=np.zeros(h.shape+(3,))
t=np.clip((f+1)/19,0,1)
im[...,0]=np.interp(t,[0,.3,.6,1],[90,130,240,255]);im[...,1]=np.interp(t,[0,.3,.6,1],[130,230,230,120]);im[...,2]=np.interp(t,[0,.3,.6,1],[250,190,120,100])
k=np.interp(s,[.35,1.2],[1,0.15]);im*=k[...,None]
I=Image.fromarray(im.astype('uint8')).resize((h.shape[1]*z,h.shape[0]*z),0)
d=ImageDraw.Draw(I)
for x in range((u0//20+1)*20,u1,20):
  d.line([((x-u0)*z,0),((x-u0)*z,I.height)],fill=(150,150,170) if x%100 else (255,0,0)); d.text(((x-u0)*z+2,0),str(x),fill=(255,255,255))
for y in range((v0//20+1)*20,v1,20):
  d.line([(0,(y-v0)*z),(I.width,(y-v0)*z)],fill=(150,150,170) if y%100 else (255,0,0)); d.text((0,(y-v0)*z+1),str(y),fill=(255,255,255))
I.save(out)

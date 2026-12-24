import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
import json,shapely
from shapely.geometry import shape
f=np.load('views/h.npy').astype(float); v=np.isfinite(f)
g=np.where(v,f,0); w=nd.gaussian_filter(v.astype(float),1.2); s=np.where(v,nd.gaussian_filter(g,1.2)/np.maximum(w,1e-6),np.nan)
gy,gx=np.gradient(s); sl=np.hypot(gx,gy)*2/1.25   # rise per yalm
flat=v&(sl<0.85)
flat=nd.binary_opening(flat,iterations=2)
lab,n=nd.label(flat)
seeds=[(900,930),(300,880),(1480,740),(1600,1250),(1400,1050),(300,745),(430,740),(576,1057),(1300,760),(690,1120),(1100,1150)]
m=np.zeros_like(flat)
for x,y in seeds:
    l=lab[y*2,x*2]
    print((x,y),l,(lab==l).sum()/4 if l else 0, s[y*2,x*2])
    if l: m|=lab==l
np.save('views/m.npy',m)
im=np.full(f.shape+(3,),240,'u1'); im[v]=(120,140,110); im[flat]=(200,200,190); im[m]=(240,200,110)
Image.fromarray(im[1200:2900,300:3400]).resize((1550,850)).save('views/mask.png')

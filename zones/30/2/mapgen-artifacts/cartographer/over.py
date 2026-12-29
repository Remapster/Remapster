import sys;sys.path.insert(0,'.')
import numpy as np
from PIL import Image
import scipy.ndimage as nd
import measure as m
u0,v0,u1,v1,z=map(int,sys.argv[1:6]);out=sys.argv[6]
h,*r=m.heights('islands',u0,v0,u1,v1)
print(h.shape,r)
W,H=(u1-u0)*z,(v1-v0)*z
k=h.shape[1]/(u1-u0)
yy,xx=np.mgrid[0:H,0:W]
hh=h[(yy*k/z).astype(int),(xx*k/z).astype(int)]
img=np.full((H,W,3),255,float)
a=np.isfinite(hh)
def rng(lo,hi,c): img[a&(hh>=lo)&(hh<hi)]=c
rng(-200,-9,(190,220,255));rng(-9,-3,(255,225,170));rng(-3,3.5,(255,255,190));rng(3.5,12,(190,230,170));rng(12,24,(150,200,140));rng(24,999,(110,160,110))
g=Image.open('gamemap.webp').convert('L');s=g.size[0]/2048
g=np.asarray(g.resize((2048,2048),Image.BICUBIC),float)[v0:v1,u0:u1]
b=nd.gaussian_filter(g,12)
d=np.clip((b-g-4)/14,0,1)
d=np.asarray(Image.fromarray((d*255).astype('uint8')).resize((W,H),Image.BICUBIC),float)[...,None]/255
img=img*(1-d*.8)+np.array([200,0,60])*d*.8
from PIL import ImageDraw
im=Image.fromarray(img.astype('uint8'));dr=ImageDraw.Draw(im)
for x in range((u0+19)//20*20,u1,20):
  dr.line([((x-u0)*z,0),((x-u0)*z,H)],fill=(120,120,200) if x%100==0 else (215,215,235));dr.text(((x-u0)*z+1,0),str(x),fill=0)
for y in range((v0+19)//20*20,v1,20):
  dr.line([(0,(y-v0)*z),(W,(y-v0)*z)],fill=(120,120,200) if y%100==0 else (215,215,235));dr.text((0,(y-v0)*z),str(y),fill=0)
im.save(out)

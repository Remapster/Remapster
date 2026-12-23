import numpy as np, json
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from shapely.geometry import shape
Image.MAX_IMAGE_PIXELS=None
import re
a=np.array(Image.open('heightmap.canyon.webp'))
print(a.shape,a.dtype,a.reshape(-1,a.shape[2]).max(0))
x0,y0,x1,y1=830,560,1100,1160
c=a[y0*4:y1*4,x0*4:x1*4]
h=c[...,0].astype(float)*0.5043-64.02
h=nd.gaussian_filter(nd.median_filter(h,7),2)
gy,gx=np.gradient(h); s=np.hypot(gx,gy)*3.2  # rise per yalm
print(np.percentile(s,[50,90,95,99]))
im=np.zeros(h.shape+(3,),np.uint8)+235
im[s>0.6]=(250,210,120); im[s>0.84]=(240,140,40); im[s>1.19]=(200,0,0)
I=Image.fromarray(im); d=ImageDraw.Draw(I)
for m in re.finditer(r'<path id="(wall-\w+)"[^>]* d="([^"]+)"',open('walls.svg').read()):
  p=[((float(x)-x0)*4,(float(y)-y0)*4) for x,y in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
  if len(p)>1: d.line(p,fill=(0,0,255),width=2)
for x in range(840,1100,20): d.text(((x-x0)*4,0),str(x),fill=0); d.line([((x-x0)*4,0),((x-x0)*4,2400)],fill=(190,190,190))
for y in range(560,1160,20): d.text((0,(y-y0)*4),str(y),fill=0); d.line([(0,(y-y0)*4),(1080,(y-y0)*4)],fill=(190,190,190))
I.crop((0,0,1080,1200)).save('views/s1.png'); I.crop((0,1200,1080,2400)).save('views/s2.png')

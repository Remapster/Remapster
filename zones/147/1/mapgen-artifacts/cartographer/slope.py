from PIL import Image;import numpy as np,json
from scipy import ndimage as N
im=np.array(Image.open("heightmap.surface.webp"));print(im[2000,2000],im[1856,1600])
s=json.load(open("heightmap.surface.json"));lo,hi=s['height']['min'],s['height']['max']
h=lo+im[...,0]/255.*(hi-lo);a=im[...,3]>0
h=N.gaussian_filter(h,1.0)
gy,gx=np.gradient(h);sl=np.hypot(gx,gy)*3.2
deg=np.degrees(np.arctan(sl))
out=np.zeros(h.shape+(3,),np.uint8)
base=np.clip((h+2)/9,0,1)*200
out[...]=base[...,None].astype(np.uint8)+30
out[deg>50]=(230,30,30);out[(deg>35)&(deg<=50)]=(240,170,40);out[~a]=0
Image.fromarray(out[1280:2960,850:3250]).resize((1600,1120),Image.BILINEAR).save("scratch/slope.png")
walk=a&(deg<50)
l,n=N.label(walk)
for p in [(800,925),(700,900),(600,860),(1200,1040),(1100,1200),(900,1220),(740,1280),(770,840),(1250,1025),(1500,1000)]:
  print(p,round(h[p[1]*2,p[0]*2],2),l[p[1]*2,p[0]*2],(l==l[p[1]*2,p[0]*2]).sum())

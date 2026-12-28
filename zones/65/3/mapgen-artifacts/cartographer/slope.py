# slope map: grey by height; yellow 35-45 deg, orange 45-55, red over 55; px ruler ticks every 10
import sys,os,numpy as np
sys.path.insert(0,os.getcwd())
from PIL import Image,ImageDraw
from scipy import ndimage as nd
a=np.array(Image.open(f'heightmap.{sys.argv[1]}.webp')).astype(float)
x0,y0,x1,y1,z=map(int,sys.argv[2:7])
print(a[2*992+0,2*860],a[2*992,2*830])  # raw samples
b=a[y0*2:y1*2,x0*2:x1*2]
h=b[...,0]*0.1663-26.7 if len(sys.argv)<9 else b[...,int(sys.argv[8])]*0.1663-26.7
m=b[...,3]>0
g=nd.gaussian_filter(h,1.0); gy,gx=np.gradient(g,0.3125); s=np.degrees(np.arctan(np.hypot(gx,gy)))
v=np.clip((h+20)/14,0,1)*160+60
o=np.stack([v,v,v],-1); o[s>35]=[235,220,60]; o[s>45]=[240,140,30]; o[s>55]=[210,30,30]; o[~m]=255
im=Image.fromarray(o.astype('uint8')).resize(((x1-x0)*z,(y1-y0)*z),0); d=ImageDraw.Draw(im)
for x in range(x0-x0%10+10,x1,10):
    d.line([((x-x0)*z,0),((x-x0)*z,im.height)],fill=(90,90,200) if x%50 else (0,0,220)); 
    if x%50==0: d.text(((x-x0)*z+2,1),str(x),fill=(0,0,0))
for y in range(y0-y0%10+10,y1,10):
    d.line([(0,(y-y0)*z),(im.width,(y-y0)*z)],fill=(90,90,200) if y%50 else (0,0,220)); 
    if y%50==0: d.text((1,(y-y0)*z+1),str(y),fill=(0,0,0))
im.save(sys.argv[7])

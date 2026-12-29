# close-up of the steepness with rulers, the game map's dark lines in cyan, walkable floor's outline in green
import numpy as np,sys,json,re
from PIL import Image,ImageDraw
from scipy import ndimage as nd
x0,y0,x1,y1=map(int,sys.argv[1:5]); z=int(sys.argv[5])
g=np.load('scratch/g.npy'); gy,gx=np.gradient(g,1/3.2); sl=np.degrees(np.arctan(np.hypot(gx,gy)))
c=slice((y0-704)*4,(y1-704)*4),slice((x0-704)*4,(x1-704)*4)
s=sl[c]; h=g[c]; v=np.nan_to_num(np.clip(s/60,0,1))
rgb=np.stack([v*200,v*200,v*180],-1); 
hh=np.clip((h+35)/75,0,1); import colorsys
base=np.stack([60+120*hh,60+60*np.sin(hh*9),160*(1-hh)+30],-1)*.55
rgb=base+rgb*.35; rgb[np.nan_to_num(s)>43]=(255,60,40); rgb[np.isnan(h)]=(225,225,235)
im=Image.fromarray(np.clip(rgb,0,255).astype('uint8')).resize(((x1-x0)*z,(y1-y0)*z),1)
gm=np.asarray(Image.open('gamemap.webp').convert('L')).astype(float); d=nd.gaussian_filter(gm,4)-gm
G=nd.zoom(d[y0//4:y1//4,x0//4:x1//4],4*z,order=1); a=np.asarray(im).copy()
m=G>13; m=m^nd.binary_erosion(m,iterations=1); a[m]=(0,255,255)
im=Image.fromarray(a); dr=ImageDraw.Draw(im)
for x in range(-(-x0//10)*10,x1,10):
    X=(x-x0)*z; dr.line([(X,0),(X,14 if x%50==0 else 6)],fill=(255,255,0))
    if x%20==0: dr.text((X+1,12),str(x),fill=(255,255,255)if 1 else 0); 
    for y in range(-(-y0//10)*10,y1,10):
        Y=(y-y0)*z; k=3 if x%50==0 and y%50==0 else 1
        dr.rectangle([X-k,Y-k,X+k,Y+k],fill=(255,255,0))
for y in range(-(-y0//20)*20,y1,20): dr.text((2,(y-y0)*z-5),str(y),fill=(255,0,255))
im.save(sys.argv[6]); print(im.size)

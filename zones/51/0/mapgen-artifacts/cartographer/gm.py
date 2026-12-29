import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
X0,Y0=320,480
a=np.array(Image.open('gamemap.webp').convert('RGB')).astype(float)
print(a[150,195],a[210,120],a[140,220],a[224,110])
q=a[...,0]-a[...,2]          # warm
bg=nd.median_filter(q,61)
d=q-bg
lum=a.mean(2); print(np.percentile(d,[50,90,95,98]))
big=np.array(Image.fromarray(d.astype(np.float32)).resize((2048,2048),3))
np.save('scratch/gmd.npy',big)
s=np.load('scratch/s.npy'); ok=np.load('scratch/base.npz')['ok']
v=np.clip(nd.gaussian_filter(big,1)*5+60,0,255).astype(np.uint8)[Y0:Y0+1408,X0:X0+1440]
v=np.array(Image.fromarray(v).resize((2880,2816)))
im=np.dstack([v,v,v]); st=(s>0.85)[::2,::2]&ok[::2,::2]
im[st]=(255,40,40); im[~ok[::2,::2]]=im[~ok[::2,::2]]//2+np.array([0,0,60],np.uint8)
im=Image.fromarray(im); dr=ImageDraw.Draw(im)
for x in range(350,1760,50): dr.line([((x-X0)*2,0),((x-X0)*2,2816)],fill=(0,90,90)) if x%100==0 else 0; dr.text(((x-X0)*2,2),str(x),fill=(0,255,255))
for y in range(500,1888,50): dr.line([(0,(y-Y0)*2),(2880,(y-Y0)*2)],fill=(0,90,90)) if y%100==0 else 0; dr.text((2,(y-Y0)*2),str(y),fill=(0,255,255))
im.save('scratch/gmov.png'); im.crop((0,0,1480,1480)).save('scratch/ov1.png'); im.crop((1300,300,2880,1700)).save('scratch/ov2.png'); im.crop((0,1200,1480,2700)).save('scratch/ov3.png'); im.crop((1100,1200,2300,2300)).save('scratch/ov4.png')

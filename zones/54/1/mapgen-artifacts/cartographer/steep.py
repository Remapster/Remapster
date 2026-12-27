import sys; sys.path.insert(0,'scratch'); sys.path.insert(0,'.')
import numpy as np
from measure import heights
from scipy import ndimage as nd
from PIL import Image,ImageDraw
x0,y0,x1,y1=600,380,1360,1530
h=heights('reef',x0,y0,x1,y1); h=h[0] if isinstance(h,tuple) else h
print(h.shape)
h=np.asarray(h,float); bad=~np.isfinite(h)
f=np.where(bad,-3,h); f=nd.median_filter(f,3)
gy,gx=np.gradient(f,1/3.2); g=np.hypot(gx,gy)
im=np.zeros(h.shape+(3,),np.uint8)
v=np.clip((f+1)/24,0,1)
import colorsys
im[...,0]=60+180*v; im[...,1]=60+180*v; im[...,2]=60+180*v
im[f<0.0]=(20,40,60)
im[(g>1.2)]=(230,60,40)
im[bad]=(255,255,255)
np.save('scratch/h.npy',f)
I=Image.fromarray(im); I.save('scratch/steep.png'); print(I.size)
for n,b in dict(a=(620,500,900,980),b=(860,570,1100,830),c=(1040,760,1300,1120),d=(860,960,1160,1240),e=(760,1180,960,1480),f=(980,1140,1200,1400)).items():
    q=I.crop([(b[0]-x0)*2,(b[1]-y0)*2,(b[2]-x0)*2,(b[3]-y0)*2]); k=2 
    q=q.resize((q.width*k,q.height*k),0); d=ImageDraw.Draw(q)
    for x in range(b[0]//20*20+20,b[2],20): d.text(((x-b[0])*4,0),str(x),fill=(0,150,255)); d.line([((x-b[0])*4,12),((x-b[0])*4,q.height)],fill=(0,90,160))
    for y in range(b[1]//20*20+20,b[3],20): d.text((0,(y-b[1])*4),str(y),fill=(0,150,255)); d.line([(24,(y-b[1])*4),(q.width,(y-b[1])*4)],fill=(0,90,160))
    q.save(f'scratch/s_{n}.png')

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as n
a=np.array(Image.open('heightmap.chamber.webp')).astype(float)
h=a[...,0]/255*59.2-8.33; m=a[...,3]>0
w=n.gaussian_filter(m*1.,2.5)
s=n.gaussian_filter(np.where(m,h,0),2.5)/np.maximum(w,1e-3)
gy,gx=np.gradient(s); sl=np.hypot(gx,gy)*9.6
ok=m&(sl<1.05)
ok=n.binary_opening(ok,iterations=3)
l,k=n.label(ok); f=l==l[800,1405]
f=n.binary_closing(f,iterations=3)
np.save('scratch/f.npy',f)
t=Image.new('RGB',(2048,2048),(250,247,240))
for q in('0_0','0_1','1_0','1_1'):
    pass
g=np.stack([np.where(m,60+3*h,250)]*3,-1).clip(0,255).astype('uint8')
g[f]=(g[f]*.5+np.array([30,150,60])*.5).astype('uint8')
im=Image.fromarray(g)
im.crop((360,460,1700,1600)).save('scratch/mask.png')
for b,nm in(((680,460,1060,860),'m1'),((380,840,900,1240),'m2'),((1000,520,1680,1200),'m3')):
    c=im.crop(b);c.resize((c.width*2,c.height*2),0).save('scratch/%s.png'%nm)

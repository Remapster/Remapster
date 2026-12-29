from PIL import Image, ImageDraw
import numpy as np
d=np.asarray(Image.open('views/mire-depth-169-185-157.png').convert('RGB').crop((34,34,1634,1634))).astype(float)
c=np.asarray(Image.open('views/mire-cover-169-185-157.png').convert('RGB').crop((34,34,1634,1634))).astype(int)
g=(c[...,1]>150)&(c[...,0]<90)&(c[...,2]<120)
print(d[g].min(0),d[g].max(0))
# luminance is monotonic from -35 to 47.3
L=d.sum(2); 
lo=L[g].min();
y=np.linspace(0,1,1)
gy,gx=np.gradient(L); s=np.hypot(gx,gy)
im=np.zeros(d.shape,np.uint8)+255
v=np.clip(255-s*22,0,255)
im[...,0]=v; im[...,1]=np.where(g,v,v*.6+100); im[...,2]=np.where(g,v*.5,v)
o=Image.fromarray(im); q=ImageDraw.Draw(o)
for k in range(176,326,8):
  x=(k-169)*1600/157; yy=(k-185)*1600/157
  if 0<x<1600: q.line((x,0,x,1600),fill=(170,190,255)); q.text((x,2),str(k),fill=(200,0,0))
  if 0<yy<1600: q.line((0,yy,1600,yy),fill=(170,190,255)); q.text((2,yy),str(k),fill=(200,0,0))
o.save('scratch/p/s.png')

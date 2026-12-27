import numpy as np
from PIL import Image
from scipy import ndimage as N
im=Image.open('gamemap.webp').convert('RGB'); print(im.size)
a=np.asarray(im).astype(float)
f=np.stack([N.median_filter(a[...,i],7) for i in range(3)],-1)
for p in [(100,60),(110,80),(60,300),(130,400),(400,400),(200,70),(300,100),(180,430),(340,360),(160,20),(440,470),(30,480),(195,372),(260,400)]: print(p,f[p[1],p[0]])
r,g,b=f[...,0],f[...,1],f[...,2]
m=(r-g)  # paper is redder
np.save('scratch/f.npy',f)
v=np.clip((m)*6,0,255).astype('uint8')
Image.fromarray(np.hstack([v,np.clip((r-b)*2.0,0,255).astype('uint8')])).resize((2048,1024)).save('scratch/seg.png')

import sys; sys.path.insert(0,'scratch')
import numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
f=np.load('scratch/f.npy'); r,g=f[...,0],f[...,1]
q=N.gaussian_filter((r-g)/r,1.0)
m=q<0.112
y,x=np.mgrid[:512,:512]
m&=(x>16)&(x<496)&(y>16)&(y<496)
l,n=N.label(m); s=N.sum(m,l,range(1,n+1)); print(sorted(s)[-8:])
im=Image.open('gamemap.webp').convert('RGB').resize((1536,1536))
ed=m^N.binary_erosion(m)
a=np.asarray(im).copy(); e=np.kron(ed,np.ones((3,3),bool)); a[e]=(255,0,0)
Image.fromarray(a).save('scratch/sea.png')

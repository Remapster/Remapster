import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
im=Image.open('heightmap.waterways.webp');a=np.array(im);print(im.mode,a.shape,a.dtype)
from scipy.ndimage import label
al=a[...,3] if a.ndim==3 else None
v=a[...,0].astype(int) if a.ndim==3 else a.astype(int)
H=np.where(al>0,v*40/255-7.02,-99)
np.save('scratch/H.npy',H)
h,b=np.histogram(H[H>-90],bins=np.arange(-8,34,1));print([(int(x),int(n)) for n,x in zip(h,b) if n])
def show(x0,y0,x1,y1,s=4):
  for y in range(y0,y1,s): print(y,' '.join('%5.1f'%H[int(y*2+1),int(x*2+1)] if H[int(y*2+1),int(x*2+1)]>-90 else '   . ' for x in range(x0,x1,s)))
show(284,476,412,588)
print();show(1756,600,1812,644)

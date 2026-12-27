import numpy as np
from PIL import Image
from scipy import ndimage as nd
a=np.asarray(Image.open('gamemap.webp').convert('RGB')).astype(float)
g=nd.gaussian_filter(a,(1.2,1.2,0))
d=g[...,0]-g[...,2]   # red minus blue: land yellow, sea grey-blue
print(a.shape, np.percentile(d,[5,20,40,50,60,80,95]))
v=np.clip(d*3,0,255).astype(np.uint8)
Image.fromarray(np.hstack([a.astype(np.uint8),np.repeat(v[...,None],3,2)])).resize((2048,1024)).save('scratch/coast.png')

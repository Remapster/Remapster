import json,numpy as np
from PIL import Image
from scipy import ndimage as nd
im=Image.open('heightmap.field.webp'); a=np.array(im); print(im.mode,a.shape,a.dtype)
for c in range(a.shape[2] if a.ndim==3 else 1):
    b=a[...,c] if a.ndim==3 else a
    print(c,b.min(),b.max(),len(np.unique(b)))

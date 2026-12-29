from PIL import Image
import numpy as np
im=Image.open('water.webp'); print(im.size,im.mode)
a=np.array(im)
for c in range(a.shape[2] if a.ndim>2 else 1):
    b=a[...,c] if a.ndim>2 else a
    ys,xs=np.nonzero(b); print(c,np.unique(b)[:20],len(xs),(xs.min(),ys.min(),xs.max(),ys.max()) if len(xs) else None)
from collections import Counter
al=a[...,3]>0
from scipy import ndimage as n
l,k=n.label(al)
for i,s in enumerate(n.find_objects(l)): print('piece',s[1].start,s[0].start,s[1].stop,s[0].stop,(l==i+1).sum())

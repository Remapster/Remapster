import sys; sys.path.insert(0,'.')
import numpy as np, measure as m
from scipy import ndimage as nd
from PIL import Image, ImageDraw
r=m.heights('cave',640,760,1300,1290)
print(type(r), [getattr(x,'shape',x) for x in r] if isinstance(r,tuple) else r.shape)
f,k,o=r
np.save('scratch/h.npy',f); print(k,o)

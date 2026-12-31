import json
from PIL import Image
import numpy as np
im=Image.open('heightmap.L0.webp');a=np.array(im);print(a.shape,a.dtype)
# 2 px of image per map px
b=a[1940:2012,1870:1930]
al=b[...,3] if b.shape[-1]==4 else b[...,0]
for r in al[::1]: print(''.join('.' if v>0 else '#' for v in r))

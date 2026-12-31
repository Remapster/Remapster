import numpy as np
from PIL import Image
im=Image.open('heightmap.arena.webp');a=np.array(im);print(a.shape,a.dtype,[np.unique(a[...,i])[:6] for i in range(a.shape[2])], a[1020,1330],a[1150,1100],a[10,10])

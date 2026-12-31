import json,numpy as np
from collections import deque
from PIL import Image
j=json.load(open('heightmap.arena.json'))
im=np.asarray(Image.open('heightmap.arena.webp'));print(im.shape,im.dtype)
g=(im[...,0] if im.ndim==3 else im).astype(float)
print(g.shape, g[1024,1024] if g.shape[0]>1100 else None)
np.save('scratch/h.npy',g)

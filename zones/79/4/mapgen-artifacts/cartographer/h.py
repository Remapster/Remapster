import json,sys,numpy as np
from PIL import Image
for t in ('island','tunnel'):
  im=Image.open(f'heightmap.{t}.webp');a=np.array(im);print(t,im.size,im.mode,a.dtype,a.shape,a.reshape(-1,a.shape[-1])[::50000][:8])

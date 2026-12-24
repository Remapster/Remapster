import json,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
for t in('surface','tunnels'):
    a=np.array(Image.open(f'heightmap.{t}.webp'));print(a.shape,a.dtype,a[1000,1000] if a.shape[0]>1000 else '')

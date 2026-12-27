import json,numpy as np
from PIL import Image
m=json.load(open('heightmap.land.json'));print({k:(v if len(str(v))<200 else '...') for k,v in m.items()})
im=np.array(Image.open('heightmap.land.webp'));print(im.shape,im.dtype)

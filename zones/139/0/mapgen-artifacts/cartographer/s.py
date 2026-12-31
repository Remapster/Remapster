import json,math
from PIL import Image
import numpy as np
m=json.load(open('heightmap.arena.json'));print({k:(v if len(str(v))<300 else '...') for k,v in m.items()})
im=Image.open('heightmap.arena.webp');print(im.size,im.mode)
a=np.array(im.convert('L')).astype(float);print(a.shape,a.max())

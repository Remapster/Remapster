import json,numpy as np
from PIL import Image
m=json.load(open('heightmap.arena.json'));print(m)
a=np.array(Image.open('heightmap.arena.webp'));print(a.shape,a.dtype,a[1560,1070],a[1000,1180],a[10,10])

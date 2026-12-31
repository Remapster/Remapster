import json
from PIL import Image
import numpy as np
m=json.load(open('heightmap.L0.json')); print(m)
a=np.array(Image.open('heightmap.L0.webp')); print(a.shape,a.dtype,a[760//1 if a.shape[0]>1500 else 0,0])

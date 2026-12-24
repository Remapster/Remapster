import json,sys
import numpy as np
from PIL import Image
m=json.load(open('heightmap.desert.json')); im=Image.open('heightmap.desert.webp'); a=np.array(im); print(im.size,im.mode,a.dtype,m)

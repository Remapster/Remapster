import json
from PIL import Image
import numpy as np
m=json.load(open('heightmap.L0.json')); print(m)
im=Image.open('heightmap.L0.webp'); print(im.size,im.mode)

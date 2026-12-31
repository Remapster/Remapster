import json
from PIL import Image
import numpy as np
j=json.load(open('heightmap.hall.json'));print(j)
im=Image.open('heightmap.hall.webp');print(im.size,im.mode)

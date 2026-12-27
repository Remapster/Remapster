# steep pixels in the west cave: position of ledge tops
import json
from PIL import Image
import numpy as np
j=json.load(open('heightmap.caves.json')); print({k:(v if len(str(v))<200 else '...') for k,v in j.items()})
im=Image.open('heightmap.caves.webp'); print(im.size,im.mode)

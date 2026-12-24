import json,numpy as np
from PIL import Image
j=json.load(open('heightmap.ground.json')); im=Image.open('heightmap.ground.webp'); print({k:v for k,v in j.items() if len(str(v))<200}); print(im.size,im.mode)

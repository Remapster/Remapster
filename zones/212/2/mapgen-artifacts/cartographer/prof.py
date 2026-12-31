import json,sys
from PIL import Image
import numpy as np
j=json.load(open('heightmap.L0.json'));print({k:(v if len(str(v))<200 else '...') for k,v in j.items()})
im=Image.open('heightmap.L0.webp');print(im.size,im.mode)

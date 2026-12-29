import json
from PIL import Image
import numpy as np
for t in ('upper','lower'):
    im=Image.open(f'heightmap.{t}.webp'); print(t,im.size,im.mode)

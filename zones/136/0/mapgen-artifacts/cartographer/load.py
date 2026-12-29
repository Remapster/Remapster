import json,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
def height(t='field'):
    j=json.load(open(f'heightmap.{t}.json'))['height']
    a=np.array(Image.open(f'heightmap.{t}.webp'))
    return a,j

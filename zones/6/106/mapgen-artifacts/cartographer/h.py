import json
from PIL import Image
import numpy as np
print(json.load(open('heightmap.cave.json')).keys())
im=Image.open('heightmap.cave.webp');print(im.size,im.mode)

import json
from PIL import Image
j=json.load(open('heightmap.halls.json'));im=Image.open('heightmap.halls.webp');print(im.size,im.mode)

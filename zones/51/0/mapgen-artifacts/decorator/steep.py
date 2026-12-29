import json,re,numpy as np
from PIL import Image,ImageDraw
from shapely.geometry import Polygon
im=Image.open('heightmap.L0.webp'); print(im.size,im.mode)

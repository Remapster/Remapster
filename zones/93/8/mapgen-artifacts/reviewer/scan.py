import json,subprocess,re
from PIL import Image
im=Image.open('views/blocks/G-7_H-8/map.webp').convert('RGB')
for x,y in [(1060,984),(1060,987),(1048,984),(1072,984)]:
    print(x,y,'#%02x%02x%02x'%im.getpixel(((x-832)*5,(y-832)*5)))

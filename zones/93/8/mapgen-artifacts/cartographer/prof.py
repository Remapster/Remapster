import json
from PIL import Image
m=json.load(open('heightmap.mine.json')); im=Image.open('heightmap.mine.webp'); print({k:v for k,v in m.items() if not isinstance(v,(list,dict))}, im.size, im.mode)

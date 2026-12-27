import json
d=json.load(open('heightmap.corridors.json'))
print({k:(v if len(str(v))<300 else str(v)[:300]) for k,v in d.items()})
from PIL import Image
im=Image.open('heightmap.corridors.webp');print(im.size,im.mode)

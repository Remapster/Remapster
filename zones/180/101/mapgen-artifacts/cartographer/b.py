import json,numpy as np,heapq
from PIL import Image
j=json.load(open('heightmap.arena.json'))
print({k:(v if len(str(v))<300 else str(v)[:200]) for k,v in j.items()})
im=Image.open('heightmap.arena.webp');print(im.size,im.mode)

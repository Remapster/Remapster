import json
from PIL import Image
import numpy as np
a=[Image.open(f'maps/{m}/heightmap.mine.webp') for m in (15,17)]
j=json.load(open('maps/15/heightmap.mine.json'))
print({k:v for k,v in j.items() if k not in('notfloor',)}.keys(), {k:j[k] for k in j if k not in('notfloor','coverage') and len(str(j[k]))<500})

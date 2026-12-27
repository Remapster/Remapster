from PIL import Image
from collections import Counter
im=Image.open('heightmap.turn-5.webp').convert('RGB')
import math
c=Counter();w=Counter()
for y in range(960,1090):
  for x in range(960,1090):
    v=im.getpixel((x,y))[0]; r=math.hypot(x-1024,y-1024)
    (c if 24<r<44 else w if r>50 else Counter())[v]+=1
print('ramp values',sorted(c)); print('wall values',sorted(w))

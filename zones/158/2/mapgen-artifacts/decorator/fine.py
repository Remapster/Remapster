import math
from PIL import Image
import numpy as np
up=np.array(Image.open('heightmap.upper.webp'))[:,:,0]; ha=np.array(Image.open('heightmap.hall.webp'))[:,:,0]
for n,cx,cy,a,s in(('ne',1216,832,up,270),('sw',832,1216,ha,200),('se',1216,1216,ha,60)):
  for r in (30,48):
    print(n,r,[int(a[int(cy+r*math.sin(math.radians(d))),int(cx+r*math.cos(math.radians(d)))]) for d in range(s,s+48)])

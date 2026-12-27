import json
from PIL import Image
import numpy as np
im=Image.open('heightmap.tunnels.webp');print(im.size,im.mode)
a=np.asarray(im).astype(float)
k=im.size[0]/2048
import math
for n,x,y,ang in [('w1',635,924,225),('w2',700,931,45),('w3',573,996,45),('w4',697,993,135),('w5',633,1057,135),('w6',703,1056,315),('n1',1017,738,135),('n2',1145,675,135)]:
  r=[]
  for d in (-24,-16,-10,-5,0,5,10,16,24):
    p=a[int((y+d*math.sin(math.radians(ang)))*k),int((x+d*math.cos(math.radians(ang)))*k)]
    r.append(np.round(p,1).tolist())
  print(n,r)

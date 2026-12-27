from PIL import Image
import numpy as np
im=np.asarray(Image.open("views/gamemap-64-64-1984-1984-x1.png").convert("L")).astype(float)
# darkest point on rays from the centre of the ring, beyond r=450, against its local surroundings
import math
cx,cy=962,962
for a in range(-90,1,3):
  best=[]
  for r in range(440,580):
    f=lambda q:im[int(round(cy+q*math.sin(math.radians(a)))),int(round(cx+q*math.cos(math.radians(a))))]
    best.append((f(r)-(f(r-7)+f(r+7))/2,r))
  best.sort(); print(a,[(r,round(v)) for v,r in best[:3]])

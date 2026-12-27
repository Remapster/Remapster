import numpy as np
from PIL import Image
im=np.array(Image.open('heightmap.cave.webp').convert('RGBA')).astype(float)
h=im[...,0]*.2294-44.94
for cx,cy in [(1010,1016),(1081,1005),(1101,1025),(1025,1063),(1038,1097)]:
    w=h[2*cy-14:2*cy+15,2*cx-14:2*cx+15]
    ys,xs=np.where(w>-8.3)
    print((cx,cy),'x',cx-7+xs.min()/2,cx-7+xs.max()/2,'y',cy-7+ys.min()/2,cy-7+ys.max()/2)

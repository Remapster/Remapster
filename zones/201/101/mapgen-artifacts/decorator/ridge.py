# height along rays from the crater's middle: where the hollow's floor turns into the ring
from PIL import Image
import numpy as np, math, os
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
im=np.asarray(Image.open(root+'/heightmap.arena.webp'));print(im.shape,im.dtype)
g=im[...,0].astype(float)
h=-3.93+(g-g.min())/(g.max()-g.min())*42.6
s=im.shape[0]/2048
for a in range(0,360,20):
    c,d=math.cos(math.radians(a)),math.sin(math.radians(a))
    print(a,' '.join('%.0f'%h[int((480+r*d)*s),int((1375+r*c)*s)] for r in range(0,190,10)))

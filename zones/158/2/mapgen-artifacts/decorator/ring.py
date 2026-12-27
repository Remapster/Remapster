import math,subprocess
from PIL import Image
import numpy as np
im=Image.open('heightmap.hall.webp');print(im.mode,im.size)
a=np.array(im)
up=np.array(Image.open('heightmap.upper.webp'))
def h(arr,mn,mx,x,y):
    s=arr.shape[0]/2048
    p=arr[int(y*s),int(x*s)]
    return p
for name,cx,cy,arr in(('ne',1216,832,up),('sw',832,1216,a),('se',1216,1216,a)):
    print(name)
    print([(d,tuple(int(v) for v in np.atleast_1d(h(arr,0,0,cx+40*math.cos(math.radians(d)),cy+40*math.sin(math.radians(d)))))) for d in range(0,360,6)])

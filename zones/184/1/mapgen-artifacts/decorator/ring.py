import sys, math, numpy as np
from PIL import Image
from scipy.ndimage import map_coordinates, gaussian_filter
g=np.asarray(Image.open(sys.argv[1]).convert('L')).astype(float)   # 1920 px, from 64
d=gaussian_filter(g,8)-gaussian_filter(g,1.2)
cx=cy=1020
prev=None
for a in range(0,360,2):
    t=math.radians(a); r=np.arange(410,560)
    x=cx+r*math.cos(t)-64; y=cy+r*math.sin(t)-64
    v=map_coordinates(d,[y,x],order=1)
    i=int(v.argmax()); print(a,r[i],round(cx+r[i]*math.cos(t)),round(cy+r[i]*math.sin(t)),round(v[i],1),end=' | ' if a%8 else '\n')

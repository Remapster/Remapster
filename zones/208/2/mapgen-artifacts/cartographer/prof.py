import math,numpy as np
from PIL import Image
a=np.array(Image.open('heightmap.L0.webp')).astype(float)
print(a.shape)
h=-17.887+a[...,0]*(31.742+17.887)/255
import json;print(json.load(open('heightmap.L0.json')))
h[a[...,3]==0]=np.nan
for n,cx,cy,gs in(('E11',630,1398,range(150,226,6)),('M9',1654,1162,range(66,130,6))):
  for g in gs:
    c,s=math.cos(math.radians(g)),math.sin(math.radians(g))
    print(n,g,(round(cx+c*40),round(cy+s*40)),'r26..60:',' '.join('%.1f'%h[round(cy+s*r),round(cx+c*r)] for r in range(26,60,2)))

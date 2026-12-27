import json
from PIL import Image
import numpy as np
Image.MAX_IMAGE_PIXELS=None
for m,row,col,pts in((1,1100,None,range(1008,1042,2)),(2,1100,None,range(1008,1042,2)),(2,340,None,range(1200,1290,6)),(2,760,None,range(1520,1554,2)),(2,850,None,range(880,1290,20))):
    im=Image.open(f'maps/{m}/heightmap.aqueduct.webp'); a=np.asarray(im)
    if m==1 or row==1100: print(m,im.size,im.mode)
    j=json.load(open(f'maps/{m}/heightmap.aqueduct.json')); 
    if row==1100: print({k:(v if len(str(v))<200 else '..') for k,v in j.items()})
    s=im.size[0]/2048
    print(m,row,[(x,tuple(int(q) for q in np.atleast_1d(a[int(row*s),int(x*s)]))) for x in pts])

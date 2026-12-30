import sys; sys.path.insert(0,'scratch')
from tor import *
import numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
im=np.asarray(Image.open('heightmap.land.webp').convert('RGBA'))[...,0].astype(float)/255*85-42.58
s=open('out/decor.svg').read()
for m in re.finditer(r'<path id="(cliff-\d+)"[^>]* d="([^"]*)"',s):
    p=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
    if len(p)>400: continue
    x0,y0=min(a for a,_ in p),min(b for _,b in p);x1,y1=max(a for a,_ in p),max(b for _,b in p)
    w=im[int(y0*4)-3:int(y1*4)+4,int(x0*4)-3:int(x1*4)+4]
    print(m[1],[round(v,1) for v in (x0,y0,x1,y1)],'h %.1f..%.1f'%(w.min(),w.max()),'max step/quarter px %.1f'%max(abs(np.diff(w,axis=0)).max(),abs(np.diff(w,axis=1)).max()))

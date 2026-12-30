# slope in degrees across +-0.5 px (1.25 yalm) at full height-map resolution; '--' no data, '##' >= 50
import sys,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
import json;R=json.load(open(f'heightmap.{sys.argv[1]}.json'))['height'];u0,v0,u1,v1=map(int,sys.argv[2:6]); im=np.asarray(Image.open(f'heightmap.{sys.argv[1]}.webp').crop([(u0-2)*4,(v0-2)*4,(u1+3)*4,(v1+3)*4])).astype(float)

def g(y,x):
    i=(y-v0+2)*4;j=(x-u0+2)*4; w=h[i-2:i+3,j-2:j+3]
    yy,xx=np.mgrid[-2:3,-2:3]*0.3125; ok=~np.isnan(w)
    if ok.sum()<8: return ' --'
    A=np.c_[xx[ok],yy[ok],np.ones(ok.sum())]; c=np.linalg.lstsq(A,w[ok],rcond=None)[0]
    a=np.degrees(np.arctan(np.hypot(c[0],c[1]))); return f'{a:3.0f}'
print('      '+' '.join(f'{x%1000:3d}' for x in range(u0,u1+1)))
for y in range(v0,v1+1): print(y,' '.join(g(y,x) for x in range(u0,u1+1)))

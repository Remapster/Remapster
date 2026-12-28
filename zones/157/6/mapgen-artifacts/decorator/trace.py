import sys
from PIL import Image
import numpy as np
im=np.asarray(Image.open('gamemap.webp').convert('L')).astype(float)
print(im.shape)
from math import *
def s(x,y):
    x0,y0=int(x),int(y);fx,fy=x-x0,y-y0
    return (im[y0,x0]*(1-fx)+im[y0,x0+1]*fx)*(1-fy)+(im[y0+1,x0]*(1-fx)+im[y0+1,x0+1]*fx)*fy
cx=cy=255.75
for a in range(0,360,3):
    t=radians(a);best=[]
    for r in np.arange(100,140,.25):
        v=s(cx+r*cos(t),cy+r*sin(t));b=(s(cx+(r-2.5)*cos(t),cy+(r-2.5)*sin(t))+s(cx+(r+2.5)*cos(t),cy+(r+2.5)*sin(t)))/2
        best.append((b-v,r))
    best.sort(reverse=True);d,r=best[0]
    print(a,r*4,round(d),'raw px',round((cx+r*cos(t)+.5)*4),round((cy+r*sin(t)+.5)*4))

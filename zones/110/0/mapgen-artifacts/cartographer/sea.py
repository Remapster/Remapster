import numpy as np
from PIL import Image
from scipy import ndimage as nd
a=np.asarray(Image.open('gamemap.webp').convert('RGB')).astype(float)
r,g,b=a[...,0],a[...,1],a[...,2]
for p in [(330,120),(420,200),(400,420),(200,115),(100,250),(320,150),(60,110),(450,300),(200,300)]:
    print(p,a[p[1]-3:p[1]+4,p[0]-3:p[0]+4].mean((0,1)).round())
x=nd.gaussian_filter(r-g,1.2); y=nd.gaussian_filter((r+g)/2-b,1.2)
def n(z):return (np.clip((z-z.min())/(np.percentile(z,99)-z.min()),0,1)*255).astype('u1')
Image.fromarray(np.hstack([n(x),n(y)])).resize((2048,1024)).save('scratch/sea.png')

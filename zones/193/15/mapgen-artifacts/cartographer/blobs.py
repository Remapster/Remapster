import numpy as np
from PIL import Image
from scipy import ndimage as nd
a=np.array(Image.open('heightmap.L0.webp'))
g=(a[...,3]<128) if (a[...,3]<128).any() else None
print(a[1984,1708],a[1000,1000],(a[...,3]<128).mean())
m=a[...,3]<128
l,n=nd.label(nd.binary_fill_holes(m[1700:3050,1400:2420]),np.ones((3,3)))
for i,s in enumerate(nd.find_objects(l),1):
    c=(l[s]==i).sum()
    if 40<c<4000: print('x %.0f-%.0f y %.0f-%.0f  px2 %.0f yalm2 %.0f'%((s[1].start+1400)/2,(s[1].stop+1400)/2,(s[0].start+1700)/2,(s[0].stop+1700)/2,c/4,c/4/2.56))

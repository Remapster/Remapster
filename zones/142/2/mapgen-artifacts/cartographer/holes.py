from PIL import Image
import numpy as np
from scipy import ndimage as nd
im=np.asarray(Image.open('heightmap.cave.webp').convert('RGBA'))
e=im[...,3]<128
l,n=nd.label(e)
for i,s in enumerate(nd.find_objects(l),1):
    a=(l[s]==i).sum()
    if a<2000:
        print(s[1].start,s[0].start,s[1].stop,s[0].stop,a,'px',round(a/10.24,1),'yalm2')
        for r in (l[s]==i): print(''.join('#' if v else '.' for v in r))

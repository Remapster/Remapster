from PIL import Image
import numpy as np
im=np.array(Image.open('heightmap.clearing.webp').convert('RGBA'));print(im.shape,im[1024,1024],im[1024,1500])
g=im[...,0].astype(float)
for name,f in (('E',lambda d:(1024,1024+d)),('W',lambda d:(1024,1024-d)),('N',lambda d:(1024-d,1024)),('S',lambda d:(1024+d,1024)),('SE',lambda d:(1024+d,1024+d)),('NW',lambda d:(1024-d,1024-d))):
    print(name,[(d,round(104.85+np.median(g[f(d)[0]-6:f(d)[0]+7,f(d)[1]-6:f(d)[1]+7])*.0973,1)) for d in range(0,640,40)])

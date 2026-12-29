import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
sl=np.load('scratch/slope.npy'); h=np.load('scratch/h.npy')
X0,Y0=320,250
ok=np.isfinite(sl)
seed=(1380-X0,900-Y0)
for lim in (0.35,0.45,0.55,0.7,0.85,1.0,1.2):
    lab,n=nd.label(ok&(sl<lim)); l=lab[seed[1],seed[0]]; m=lab==l
    print(lim, m.sum(), (ok&(sl<lim)).sum(), [ (p,bool(m[p[1]-Y0,p[0]-X0])) for p in ((784,592),(432,1010),(1616,944),(1450,1120),(1000,1620),(520,1500),(800,800),(740,1500),(640,1200))])
    if lim in (0.45,0.55,0.7):
        rgb=np.dstack([np.where(ok,90,20)]*3).astype('uint8'); rgb[ok&(sl>=lim)]=255; rgb[m]=(40,120,40)
        Image.fromarray(rgb).save(f'scratch/flood{lim}.png')
# coast check
g=Image.open('gamemap.webp').convert('RGBA'); g=g.resize((2048,2048),3); print(np.array(g)[1000,1000])
import subprocess

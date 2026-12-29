import sys; sys.path.insert(0,'.')
import numpy as np, measure
from PIL import Image
from scipy import ndimage as nd
X0,Y0=320,250
r=measure.heights('land',X0,Y0,1760,1840)[0]; f=np.isfinite(r)
a=np.where(f,r,1e3); lo=nd.minimum_filter(a,3); b=np.where(f,r,-1e3); hi=nd.maximum_filter(b,3)
rng=hi-lo
np.save('scratch/rng.npy',rng.astype('f4'))
for lim in (0.8,1.1,1.5,1.8):
    free=f&(rng<lim); lab,n=nd.label(free); l=lab[(900-Y0)*4,(1380-X0)*4]
    c=np.bincount(lab.ravel()); c[0]=0; big=np.argsort(-c)[:14]
    print(lim,[(int(k),int(c[k]/16)) for k in big],'hub',l)
    if lim in(1.1,1.5):
        rgb=np.zeros(f.shape+(3,),'uint8')+20; rgb[f&~free]=255
        pal=[(40,140,40),(150,60,60),(60,80,190),(170,140,40),(140,60,160),(40,150,160),(200,110,50),(110,110,110),(90,160,90),(180,90,120),(90,60,40),(60,120,90),(150,150,90),(100,90,170)]
        rgb[free]=(75,75,75)
        for k,p in zip(big,pal): rgb[lab==k]=p
        q=rgb[::4,::4].copy(); w=(f&~free).reshape(1590,4,1440,4).any((1,3)); q[w]=255
        Image.fromarray(q).save(f'scratch/f2_{lim}.png')

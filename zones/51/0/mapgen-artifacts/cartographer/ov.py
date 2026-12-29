import numpy as np
from PIL import Image
from scipy import ndimage as nd
sl=np.load('scratch/slope.npy'); ok=np.isfinite(sl)
g=np.array(Image.open('views/gamemap-64-64-1984-1984-x1.png').convert('RGB')).astype(float)
G=np.zeros((2048,2048,3)); G[64:1984,64:1984]=g
c=G[250:1840,320:1760].copy()
m=c.mean((0,1)); c=np.clip((c-200)*2+140,0,255)
e=ok^nd.binary_erosion(ok,iterations=1); c[e]=(220,0,0)
c[np.nan_to_num(sl)>0.9]=(30,0,200)
im=Image.fromarray(c.astype('uint8')); im.crop((0,0,1440,800)).save('scratch/ovN.png'); im.crop((0,700,1440,1590)).save('scratch/ovS.png')

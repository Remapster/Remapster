import numpy as np,heapq
from PIL import Image
im=np.asarray(Image.open('views/forest-depth-190-199-152.png').convert('RGB')).astype(int)
# picture px -> map unit
k=(1187-50)/144
def px(u,v): return int(round(50+(u-192)*k)),int(round(105+(v-208)*k))
lum=im.sum(2)
print({(u,v):tuple(im[px(u,v)[::-1]]) for u,v in [(227,280),(212,262),(240,310),(226,243),(265,264),(250,284),(225,264),(320,280)]})
np.save('scratch/lum.npy',lum)

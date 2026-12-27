from PIL import Image
import numpy as np
from scipy import ndimage as nd
im=np.array(Image.open('heightmap.desert.webp'))
ok=im[...,3]>0
h=im[...,0].astype('f4')*25/255-10.15
def ds(a): return a.reshape(4096,2,4096,2).mean((1,3))
H=ds(np.where(ok,h,14.85)); V=ds(ok.astype('f4'))>.5
np.save('scratch/H.npy',H);np.save('scratch/V.npy',V)
M=nd.median_filter(H,7)
G=nd.gaussian_filter(M,1.2)
gy,gx=np.gradient(G,0.625)
S=np.hypot(gx,gy)
np.save('scratch/S.npy',S);np.save('scratch/M.npy',M)
v=(np.clip(S/2,0,1)*255).astype('u1')
Image.fromarray(255-v[680:3240,600:3800]).resize((1600,1280)).save('scratch/slope.png')

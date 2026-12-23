import numpy as np, json
from PIL import Image
from scipy import ndimage as nd
a=np.load('scratch/tex2048.npy').astype(int)
R,G,B=a[...,0],a[...,1],a[...,2]
m=(B>0.74*G)&(R>=G-4)&((R+G+B)>150)
m=nd.binary_opening(m,iterations=2)
m=nd.binary_closing(m,iterations=4)
m=nd.binary_opening(m,iterations=3)
Image.fromarray((m*255).astype(np.uint8)).crop((448,392,1728,1568)).save('scratch/pathmask.png')
np.save('scratch/pathmask.npy',m)

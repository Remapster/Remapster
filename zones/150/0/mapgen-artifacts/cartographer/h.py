import numpy as np
from PIL import Image
im=np.array(Image.open('heightmap.L0.webp').convert('RGBA'))
print(im.shape)
for n,(a,b,c,d) in {'t2a82c':(1250,945,1269,964),'t54830':(1303,897,1323,917),'tf62e0':(1356,898,1376,918)}.items():
    print(n,a,b)
    s=im[b*2:d*2,a*2:c*2]
    np.set_printoptions(linewidth=250)
    print('R');print(s[:,:,0]); print('G');print(s[::2,::2,1]); print('A min',s[...,3].min())

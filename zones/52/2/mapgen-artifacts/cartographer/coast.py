import numpy as np
from PIL import Image
im=np.asarray(Image.open('gamemap.webp').convert('RGB')).astype(int)
for (x,y) in [(100,150),(300,175),(400,160),(60,250),(120,300),(350,430),(300,300),(430,250),(250,130),(150,100),(430,100),(480,400),(205,250),(30,130),(110,185),(250,440),(330,140)]:
    b=im[y-3:y+4,x-3:x+4].reshape(-1,3).mean(0); print((x,y),b.round(),round(b[0]-b[2]))
rb=im[...,0]-im[...,2]
from scipy.ndimage import gaussian_filter
g=gaussian_filter(rb.astype(float),1)
Image.fromarray(np.clip(g*2.5,0,255).astype('uint8')).resize((1536,1536)).save('scratch/rb.png')

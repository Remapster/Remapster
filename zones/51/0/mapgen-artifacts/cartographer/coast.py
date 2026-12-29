import numpy as np, json
from PIL import Image
from scipy import ndimage as nd
g=np.array(Image.open('gamemap.webp').convert('RGBA')).astype(float)
print(g[:,:,3].min(),g[:,:,3].max())
for n,(x,y) in dict(sea=(900,500),sea2=(1350,1500),sea3=(300,650),sea4=(1700,1300),land=(800,1200),out=(300,1700),high=(800,520),bay=(480,1250)).items(): print(n,g[y//4,x//4])
r,b=g[...,0],g[...,2]
d=nd.gaussian_filter(b-r,1.6); 
im=np.clip((d+130)*1.6,0,255).astype('uint8'); Image.fromarray(im).resize((1536,1536)).save('scratch/sea.png')
print(np.percentile(d,[5,25,50,75,95]))

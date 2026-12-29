import re,json,numpy as np
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
im=np.array(Image.open('heightmap.surface.webp').resize((2048,2048),0)).astype(int)
s=open('out/drawing.svg').read()
m=Image.new('L',(2048,2048));d=ImageDraw.Draw(m)
for i in (1,2,3,4,5,6,7,8):
  q=re.search(r'id="floor-%d"[^>]* d="([^"]*)"'%i,s).group(1).split('Z')[0]
  n=[int(x) for x in re.findall(r'\d+',q)]; d.polygon(list(zip(n[::2],n[1::2])),fill=1)
M=(np.array(m)==1)&(im[...,3]>0)
h=-28.95+im[...,0]/255*345.4
print(np.percentile(h[M],[0,5,25,50,75,95,100]))

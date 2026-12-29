import re,numpy as np
from PIL import Image,ImageDraw
S=4;X0,Y0,X1,Y1=540,760,1540,1340
a=np.array(Image.open('heightmap.land.webp').crop((X0*S,Y0*S,X1*S,Y1*S)))[::2,::2]
h=a[:,:,0]/3-42.58; al=a[:,:,3]>0
base=np.where(np.arange(h.shape[1])[None,:]/2+X0<1040,4.1,-20.0)
rel=np.where(al,h-base,-3)
v=np.clip((rel+2)/12,0,1)
im=Image.fromarray((np.stack([v*255,v*200,90*np.ones_like(v)],-1)).astype(np.uint8)); im=im.resize((im.width,im.height)); d=ImageDraw.Draw(im)
s=open('drawing.svg').read();n=0
for t in re.findall(r'<path[^>]*>',s):
    if 'rm-s-slope' not in t: continue
    q=[float(x) for x in re.findall(r'-?\d+\.?\d*',re.search(r'\sd="([^"]+)"',t).group(1))]; n+=1
    d.line([((x-X0)*2,(y-Y0)*2) for x,y in zip(q[::2],q[1::2])],fill=(0,255,255),width=3)
for x in range(576,1540,64): d.line([((x-X0)*2,0),((x-X0)*2,1160)],fill=(80,80,80)); d.text(((x-X0)*2,2),str(x),fill='white')
for y in range(768,1340,64): d.line([(0,(y-Y0)*2),(2000,(y-Y0)*2)],fill=(80,80,80)); d.text((2,(y-Y0)*2),str(y),fill='white')
im.save('scratch/arch.png');print(n,im.size)

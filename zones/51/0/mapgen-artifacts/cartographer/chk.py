import sys; sys.path[:0]=['scratch']
import re; from PIL import Image, ImageDraw
im=Image.open('scratch/l0.png').point(lambda v:min(255,int(v*2+15)))
import numpy as np
s=np.load('scratch/s.npy')[::2,::2]; ok=np.load('scratch/base.npz')['ok'][::2,::2]
a=np.asarray(im).copy(); y,x=np.nonzero((s>.8)&ok); a[y+960,x+640]=(255,60,60); im=Image.fromarray(a); d=ImageDraw.Draw(im)
t=open('out/drawing.svg').read()
for e in re.findall(r'<path id="(?:wall-4\d\d|ledge-1)"[^>]*>',t):
    for sub in re.search(r' d="([^"]+)"',e)[1].split('M')[1:]:
        p=[(int(u)*2,int(v)*2) for u,v in re.findall(r'(\d+),(\d+)',sub)]; p+=p[:1] if 'Z' in sub else []; d.line(p,fill=(90,255,255),width=3)
im.crop((760,1080,2160,2440)).save('scratch/c1.png'); im.crop((2060,1360,3360,2720)).save('scratch/c2.png'); im.crop((880,2260,2160,3540)).save('scratch/c3.png')

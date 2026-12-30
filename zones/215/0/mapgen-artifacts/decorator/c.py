from pic import *
b=(1244,1018,1384,1186); z=12
im=base(b,z)
walls=[r for kk,v in D.items() if kk.startswith('wall-') for r in [v]]
for n in TK: outline(im,F[n],b,z,(0,0,0),2)
outline(im,G,b,z,(255,0,255),2)
d=ImageDraw.Draw(im)
from PIL import ImageFont
for n in TK:
    p=F[n].representative_point(); d.text(((p.x-b[0])*z,(p.y-b[1])*z),n[6:],fill=(255,255,255),stroke_width=2,stroke_fill=(0,0,0),font=ImageFont.load_default(18))
im.save('scratch/c.png')
s=im.size
for i,(x,y) in enumerate(((0,0),(s[0]//2,0),(0,s[1]//2),(s[0]//2,s[1]//2))): im.crop((x,y,x+s[0]//2,y+s[1]//2)).save(f'scratch/c{i}.png')

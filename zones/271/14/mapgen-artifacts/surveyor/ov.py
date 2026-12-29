import re
from PIL import Image,ImageDraw,ImageFont
im=Image.open('views/cave-depth-200.5-195-122.png').convert('RGB')
W=im.size[0]; print(im.size)
# plot frame: 200.5..322.5 ; margins estimated from 1400px version: x34..1434
s=(W-0)/im.size[0]
pw=1200; ox=34; oy=35
k=pw/122
d=ImageDraw.Draw(im)
for m in re.finditer(r'<path id="([^"]*)" class="([^"]*)"[^>]*d="([^"]*)"',open('views/walls-all.svg').read()):
    n=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[3])]
    pts=[(ox+(x/4-200.5)*k,oy+(y/4-195)*k) for x,y in n]
    if m[3].strip().endswith('Z'): pts.append(pts[0])
    d.line(pts,fill=(255,0,60),width=3); print(m[1],m[2],len(n),n[0],n[-1])
im.crop((250,60,1100,1200)).save('views/ov.png')

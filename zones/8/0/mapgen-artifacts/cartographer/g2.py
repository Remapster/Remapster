import sys
from PIL import Image,ImageDraw
a=Image.open("scratch/dd.png").convert('RGB'); k=a.width/320; d=ImageDraw.Draw(a)
for x in range(900,1230,20):
    X=(x-900)*k; d.line([(X,0),(X,a.height)],fill=(255,255,0) if x%100==0 else (120,160,200)); d.text((X+2,2),str(x),fill=(255,0,0))
for y in range(620,940,20):
    Y=(y-610)*k; d.line([(0,Y),(a.width,Y)],fill=(255,255,0) if y%100==0 else (120,160,200)); d.text((2,Y),str(y),fill=(255,0,0))
import re
s=open('out/drawing.svg').read()
for i in ('wall-1','wall-2','wall-t93c13'):
    p=re.search(f'id="{i}".*? d="([^"]*)"',s).group(1); q=[tuple(float(v) for v in t.split(',')) for t in re.findall(r'[\d.]+,[\d.]+',p)]
    d.line([((x-900)*k,(y-610)*k) for x,y in q],fill=(255,0,0),width=3)
a.save('scratch/arch.png')

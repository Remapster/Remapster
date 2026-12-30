import sys
from PIL import Image,ImageDraw
import re
im=Image.open('scratch/rm-water-fade.png').convert('L')
t=open('preview/map.svg').read(); i=t.find('<mask id="rm-water-fade"'); m=re.search(r'<image x="0" y="([\d.]+)" width="512" height="([\d.]+)"',t[i:])
y0,h=float(m[1])*4,float(m[2])*4
o=Image.new('L',(2048,2048),255);o.paste(im.resize((2048,round(h))),(0,round(y0)))
o=o.convert('RGB');d=ImageDraw.Draw(o)
s=open('out/decor.svg').read()
for p in re.findall(r'id="(water\.sea|coast[^"]*)"[^>]* d="([^"]+)"',s):
    for r in p[1].split('M')[1:]:
        q=[tuple(map(float,x.split(','))) for x in re.findall(r'[\d.]+,[\d.]+',r)]
        d.line(q+(q[:1] if 'Z' in r else []),fill=(0,110,255) if p[0]=='water.sea' else (255,0,0),width=3)
o.resize((1200,1200)).save(sys.argv[1])

# overlay the preview's lines on a view: ov.py view.png svg group u0 v0 side out
import sys,re
from PIL import Image,ImageDraw
v,svg,g,u0,v0,side,out=sys.argv[1:]; u0,v0,side=float(u0),float(v0),float(side)
im=Image.open(v).convert('RGB'); m=34; w=im.width-2*m
s=open(svg).read(); part=s.split('id="%s"'%g)[1].split('</g>')[0]
d=ImageDraw.Draw(im); n=0
for p in re.findall(r' d="([^"]+)"',part):
    pts=[(float(a)/4,float(b)/4) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',p)]
    d.line([(m+(x-u0)/side*w,m+(y-v0)/side*w) for x,y in pts],fill=(255,0,255),width=3); n+=1
im.save(out); print(n)

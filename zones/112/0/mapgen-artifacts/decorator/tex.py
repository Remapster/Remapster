"""tex.py x0 y0 x1 y1 zoom out.png : texture tiles crop with the drawing's lines in red (xi fails on tiled textures)"""
import sys,re
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
x0,y0,x1,y1=map(int,sys.argv[1:5]);z=int(sys.argv[5])
out=Image.new('RGB',((x1-x0)*z,(y1-y0)*z))
for r in range(4):
  for c in range(4):
    a,b=max(x0,c*512),max(y0,r*512);d,e=min(x1,c*512+512),min(y1,r*512+512)
    if a>=d or b>=e: continue
    im=Image.open(f'texturemap.field.{r}_{c}.webp').convert('RGB').crop(((a-c*512)*16,(b-r*512)*16,(d-c*512)*16,(e-r*512)*16)).resize(((d-a)*z,(e-b)*z),Image.LANCZOS)
    out.paste(im,((a-x0)*z,(b-y0)*z))
if len(sys.argv)<8:
  g=ImageDraw.Draw(out)
  for m in re.finditer(r'class="rm-s-wall[^>]* d="([^"]+)"',open('drawing.svg').read()):
    n=[float(v) for v in re.findall(r'-?[\d.]+',m[1])]
    g.line([((n[i]-x0)*z,(n[i+1]-y0)*z) for i in range(0,len(n)-1,2)],fill=(255,0,0),width=2)
out.save(sys.argv[6])

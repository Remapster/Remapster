import re
from PIL import Image,ImageDraw
import sys
s=open("views/walls-all.svg").read()
bx=(205,190,292,275);k=14
im=Image.open("views/ground-depth-205-196.5-87.png")
W=Image.new("RGB",(int((bx[2]-bx[0])*k),int((bx[3]-bx[1])*k)),"white")
g=Image.open("views/ground-depth-205-196.5-87.png").convert("RGB").crop((34,34,1234,1234)).resize((87*k,87*k))
W.paste(g,(0,int(6.5*k)))
d=ImageDraw.Draw(W)
for m in re.finditer(r'<path [^>]*[^>]* d="([^"]+)"',s):
    p=[(float(a)/4,float(b)/4) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[1])]
    d.line([((x-bx[0])*k,(y-bx[1])*k) for x,y in p],fill=(255,40,200),width=4)
W.save("scratch/overlay.png")

import re,sys
from PIL import Image,ImageDraw
png,u,v,s,out=sys.argv[1],*map(float,sys.argv[2:5]),sys.argv[5]
im=Image.open(png).convert('RGB');k=1200/s;d=ImageDraw.Draw(im)
for p in re.findall(r'<path id="wall[^>]*? d="([^"]+)"',open('views/walls-all.svg').read()):
    q=[(34+(float(a)/4-u)*k,34+(float(b)/4-v)*k) for a,b in re.findall(r'([-\d.]+),([-\d.]+)',p)]
    if 'Z' in p:q.append(q[0])
    d.line(q,fill=(255,40,220),width=3)
im.save(out)

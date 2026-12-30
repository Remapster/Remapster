import re,base64,io,sys
from PIL import Image
t=open('preview/map.svg').read()
for m in ('rm-water-fade','rm-sea-fade'):
    i=t.find('<mask id="%s"'%m); b=t[i:t.find('</mask>',i)]
    h=re.search(r'base64,([^"]+)',b)
    if not h: print(m,b[:400]); continue
    im=Image.open(io.BytesIO(base64.b64decode(h.group(1)))).convert('RGBA'); s=im.size[0]/2048; print(m,im.size)
    im.save('scratch/%s.png'%m)
    for y in (1000,1020,1050,1065,1080,1100,1130,1160,1220): print(y,[im.getpixel((int(x*s),int(y*s)))[0:4:3] for x in (300,340,380,400,420,440,450,460)])

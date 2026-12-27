import sys
from PIL import Image,ImageDraw
L=sys.argv[2:]; o=Image.new('RGB',(480*4,500*((len(L)+3)//4)),'white'); d=ImageDraw.Draw(o)
for i,p in enumerate(L):
    m=Image.open(p).convert('RGB'); f=m.size[0]/512
    x,y=i%4*480,i//4*500; o.paste(m.crop([int(v*f) for v in (236,236,276,276)]).resize((480,480)),(x,y+20)); d.text((x+4,y+4),p.split('/')[-1],fill='black')
o.save(sys.argv[1])

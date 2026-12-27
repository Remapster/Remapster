import sys
from PIL import Image,ImageDraw
im=Image.open('gamemap.webp').convert('RGB')
def crop(n,x0,y0,x1,y1,z):
    c=im.crop((x0//4,y0//4,x1//4,y1//4)).resize(((x1-x0)*z//2,(y1-y0)*z//2),Image.BICUBIC);d=ImageDraw.Draw(c)
    for q in range(0,2050,50):
        x=(q-x0)*z/2;y=(q-y0)*z/2;col=(220,40,40) if q%100==0 else (120,120,230)
        d.line([(x,0),(x,c.height)],fill=col);d.line([(0,y),(c.width,y)],fill=col)
        if q%100==0:d.text((x+2,1),str(q),fill=(0,0,0));d.text((1,y),str(q),fill=(0,0,0))
    c.save('scratch/cg_%s.png'%n)
crop('nw',440,440,1160,1160,4)
crop('sw',80,1140,1000,1860,3)
crop('e',1040,600,2000,1300,3)
crop('se',1240,1680,1720,2000,3)

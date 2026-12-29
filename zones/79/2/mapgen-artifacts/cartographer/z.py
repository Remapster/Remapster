import sys
from PIL import Image,ImageOps,ImageEnhance,ImageDraw
im=Image.open('gamemap.webp').convert('RGB')
x0,y0,x1,y1,z=map(int,sys.argv[1:6])
c=im.crop((x0//4,y0//4,x1//4,y1//4)); c=ImageOps.autocontrast(c,cutoff=2); c=ImageEnhance.Color(c).enhance(1.6)
c=c.resize(((x1-x0)*z,(y1-y0)*z),Image.BICUBIC); d=ImageDraw.Draw(c)
for x in range(x0//50*50+50,x1,50): d.line([((x-x0)*z,0),((x-x0)*z,8)],fill=(0,0,255),width=2); d.text(((x-x0)*z+2,8),str(x),fill=(0,0,255))
for y in range(y0//50*50+50,y1,50): d.line([(0,(y-y0)*z),(8,(y-y0)*z)],fill=(0,0,255),width=2); d.text((10,(y-y0)*z-5),str(y),fill=(0,0,255))
c.save(sys.argv[6])

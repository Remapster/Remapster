import sys
from PIL import Image,ImageDraw
Image.MAX_IMAGE_PIXELS=None
src,out,x0,y0,x1,y1,z=sys.argv[1:3]+[int(v) for v in sys.argv[3:]] if 0 else (sys.argv[1],sys.argv[2],*map(int,sys.argv[3:]))
i=Image.open(src).convert('RGB');k=i.width/2048
c=i.crop([int(v*k) for v in (x0,y0,x1,y1)]).resize(((x1-x0)*z,(y1-y0)*z),1)
d=ImageDraw.Draw(c)
for x in range((x0//20+1)*20,x1,20): d.line([((x-x0)*z,0),((x-x0)*z,8 if x%100 else 16)],fill=(255,0,0)); d.text(((x-x0)*z+2,0),str(x),fill=(255,0,0)) if x%40==0 else 0
for y in range((y0//20+1)*20,y1,20): d.line([(0,(y-y0)*z),(8,(y-y0)*z)],fill=(255,0,0)); d.text((10,(y-y0)*z-5),str(y),fill=(255,0,0)) if y%40==0 else 0
c.save(out)

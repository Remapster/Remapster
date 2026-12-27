import numpy as np
from PIL import Image, ImageDraw
f=np.load('scratch/h.npy'); s=3.2
gy,gx=np.gradient(f); g=np.degrees(np.arctan(np.hypot(gx,gy)*s))
c=np.zeros(f.shape+(3,),np.uint8)+70
def put(m,col): c[m]=col
put(np.isfinite(f),(130,20,20))
for lo,hi,col in((50,65,(220,90,60)),(40,50,(240,220,90)),(-1,40,(235,235,235))):put((g>lo)&(g<=hi),col)
put((g<=40)&(f>-1.7)&(f<1.7),(120,220,120)); put((g<=40)&(f>=1.7),(120,160,250)); put((g<=40)&(f<-4.6),(40,40,60))
im=Image.fromarray(c)
def sheet(b,n,z=4):
    x0,y0,x1,y1=b; i=im.crop((x0-640,y0-760,x1-640,y1-760)).resize(((x1-x0)*z,(y1-y0)*z),0); d=ImageDraw.Draw(i)
    for x in range(-(-x0//20)*20,x1,20): d.line([((x-x0)*z,0),((x-x0)*z,i.height)],fill=(90,90,90)); d.text(((x-x0)*z+1,0),str(x),fill=(0,0,255))
    for y in range(-(-y0//20)*20,y1,20): d.line([(0,(y-y0)*z),(i.width,(y-y0)*z)],fill=(90,90,90)); d.text((0,(y-y0)*z),str(y),fill=(0,0,255))
    i.save(f'scratch/slope-{n}.png')
sheet((676,796,986,1030),'nw',5); sheet((676,1010,1030,1246),'sw',5); sheet((900,796,1286,1012),'e',4)

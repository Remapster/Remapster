import numpy as np
from PIL import Image,ImageDraw
a=np.asarray(Image.open('heightmap.cave.webp')).astype(float)
print(a[930,1184],a[1100,1092],a[824,695])
h=a[...,0]*0.16274-6.47
print(h[930,1184],h[1100,1092])
x0,y0,x1,y1=770,760,1330,1370
w=h[y0:y1,x0:x1]
def ext(r,f):
    out=w.copy()
    for dy in range(-r,r+1):
        for dx in range(-r,r+1):
            if dx*dx+dy*dy<=r*r: out=f(out,np.roll(np.roll(w,dy,0),dx,1))
    return out
d=ext(2,np.maximum)-ext(2,np.minimum)   # over 4 px = 1.25 yalm
img=np.zeros(w.shape+(3,),np.uint8)+255
img[a[y0:y1,x0:x1,3]<128]=(170,170,170)
for t,c in((1.0,(255,225,120)),(1.4,(255,140,0)),(1.8,(200,0,0)),(2.4,(60,0,90))): 
    img[(d>=t)&(a[y0:y1,x0:x1,3]>=128)]=c
im=Image.fromarray(img).resize(((x1-x0)*3,(y1-y0)*3),0);dr=ImageDraw.Draw(im)
for x in range(x0,x1,20): dr.line([((x-x0)*3,0),((x-x0)*3,im.height)],fill=(150,190,255));dr.text(((x-x0)*3+1,1),str(x),fill=0)
for y in range(y0,y1,20): dr.line([(0,(y-y0)*3),(im.width,(y-y0)*3)],fill=(150,190,255));dr.text((1,(y-y0)*3),str(y),fill=0)
im.save('scratch/steep.png')

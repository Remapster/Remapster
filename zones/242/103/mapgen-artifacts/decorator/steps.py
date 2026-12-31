import math
from PIL import Image
im=Image.open('heightmap.tower.webp');print(im.mode,im.size)
def f(a,r):
    x=1024+r*math.sin(math.radians(a));y=1228-r*math.cos(math.radians(a))
    return im.getpixel((round(x),round(y)))
for lo,hi in ((-40,2),(-140,-110),(88,136)):
    prev=None;out=[]
    for i in range(lo*10,hi*10):
        v=f(i/10,405)
        if v!=prev: out.append((i/10,v))
        prev=v
    print(out[:90])

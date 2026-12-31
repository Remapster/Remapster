import json
from PIL import Image
im=Image.open('heightmap.arena.webp'); print(im.size,im.mode)

t=Image.open('texturemap.arena.webp').convert('RGBA'); print(t.size, t.getpixel((10,10)), t.getpixel((1024*t.size[0]//2048,896*t.size[0]//2048)))
s=t.size[0]/2048
a=t.getchannel('A')
rgb=t.convert("RGB")
def solid(x,y): return sum(rgb.getpixel((int(x),int(y))))<690
# radial profile of last solid floor from corner centre, for NW mirrored to all four
import math
for name,sx,sy in (('NW',-1,-1),('NE',1,-1),('SE',1,1),('SW',-1,1)):
    out=[]
    for d in range(18,73,3):
        r=0;last=0
        while r<420:
            x=1024+sx*r*math.sin(math.radians(d)); y=896+sy*r*math.cos(math.radians(d))
            if r>150 and not solid(x,y): break
            last=r; r+=2
        out.append((round(1024+sx*last*math.sin(math.radians(d))),round(896+sy*last*math.cos(math.radians(d)))))
    print(name,out)

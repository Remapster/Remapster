# game map outline: darkest pixel along rays from the centre, in map px (shift applied)
import math
from PIL import Image
im=Image.open('gamemap.webp').convert('L').resize((2048,2048),Image.BICUBIC)
def at(x,y): return im.getpixel((int(round(x+4)),int(round(y+3))))
c=1020
for a in range(0,360,3):
    t=math.radians(a); best=None
    for r in range(460,575):
        x,y=c+r*math.cos(t),c+r*math.sin(t)
        # contrast against both sides, along the ray
        v=at(x,y)-(at(x+9*math.cos(t),y+9*math.sin(t))+at(x-9*math.cos(t),y-9*math.sin(t)))/2
        if best is None or v<best[0]: best=(v,r,round(x),round(y))
    print(a,best[1],best[2],best[3],round(best[0]))

import json
from PIL import Image
P=[(x,y) for y,xs in {768:[696,792,888,1176,1272,1368],864:[696,792,1272,1368],992:[696,1368],1088:[696,792,888,1176,1272,1368],1184:[696,792,888,984,1080,1176,1272,1368],1280:[984,1080],1376:[984,1080],1472:[984,1080]}.items() for x in xs]
h=Image.open('heightmap.field.webp').convert('RGB'); print(h.size)
t=[Image.open(f'texturemap.field.{a}_{b}.webp').size for a in (0,1) for b in (0,1)]; print(t)
s=h.size[0]/2048
for x,y in P:
    f=lambda a,b:h.getpixel((int(a*s),int(b*s)))
    print((x,y),f(x,y),f(x-3,y-3),f(x+3,y+3),'around',f(x+14,y+14),f(x-14,y))

import re
from PIL import Image, ImageDraw
s=open('views/walls-all.svg').read()
P=[[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',d)] for d in re.findall(r' d="([^"]+)"',s)]
def crop(n,x0,y0,w,k):
    base=None
    im=Image.new('RGB',(w*k,w*k),'white'); d=ImageDraw.Draw(im)
    for p in P: d.line([((x-x0)*k,(y-y0)*k) for x,y in p],fill=(200,0,150),width=2)
    im.save(n)
crop('views/w-crag.png',1040,560,256,3)
crop('views/w-tunE.png',1330,530,130,5)
crop('views/w-tunW.png',610,610,130,5)

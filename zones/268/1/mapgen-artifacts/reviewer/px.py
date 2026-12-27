import glob,os
from PIL import Image
f=max(glob.glob('views/map-832-*x6.png'),key=os.path.getmtime); im=Image.open(f).convert('RGB'); print(f,im.size)
x0,y0=[int(v) for v in os.path.basename(f).split('-')[1:3]]
for n,x,y in(('west',846,1156),('west',860,1156),('east',908,1219),('east',922,1219)):
    print(n,x,[(dy,im.getpixel(((x-x0)*6,(y+dy-y0)*6))) for dy in(-36,-28,-20,-14,-10,-6,-4,4,6,10,14,20,28) if (y+dy-y0)*6<im.size[1]])

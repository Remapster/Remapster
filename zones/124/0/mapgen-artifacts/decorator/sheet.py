import glob
from PIL import Image
f=[x for i in range(1,9) for x in glob.glob(f'views/p{i}/*.png')+glob.glob(f'views/p{i}/*.webp')]
im=[Image.open(x).convert('RGB') for x in f]
im=[(a.resize((400*a.width//max(a.size),400*a.height//max(a.size))) if max(a.size)<700 else a.resize((640,640*a.height//a.width))) for a in im]
W=Image.new('RGB',(1300,1700));x=y=h=0
for a in im:
    if x+a.width>1300:x=0;y+=h+8;h=0
    W.paste(a,(x,y));x+=a.width+8;h=max(h,a.height)
W.crop((0,0,1300,y+h)).save('views/sheet.png')

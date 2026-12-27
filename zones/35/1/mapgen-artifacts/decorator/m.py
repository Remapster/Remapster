from PIL import Image
import sys
f=sys.argv[2:]
x=y=h=0;W=Image.new('RGB',(1500,2000),'white')
for p in f:
    i=Image.open('views/'+p).convert('RGB')
    if x+i.width>1500: x=0;y+=h+8;h=0
    W.paste(i,(x,y));x+=i.width+8;h=max(h,i.height)
W.crop((0,0,1500,y+h)).save(sys.argv[1])

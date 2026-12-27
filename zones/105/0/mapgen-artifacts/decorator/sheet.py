import sys
from PIL import Image
out=sys.argv[1]; ims=[Image.open(p).convert('RGB') for p in sys.argv[2:]]
x=y=rh=0; W=1900; pos=[]
for i in ims:
    if x+i.width>W and x: y+=rh+6; x=rh=0
    pos.append((x,y)); x+=i.width+6; rh=max(rh,i.height)
c=Image.new('RGB',(W,y+rh),'white')
for i,p in zip(ims,pos): c.paste(i,p)
c.save(out)

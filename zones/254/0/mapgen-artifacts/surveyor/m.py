import sys
from PIL import Image
o=sys.argv[1];ims=[Image.open(p).convert('RGB') for p in sys.argv[2:]]
ims=[i.resize((800,int(i.height*800/i.width))) for i in ims]
c=2;h=max(i.height for i in ims);r=(len(ims)+1)//2
m=Image.new('RGB',(1600,h*r))
for k,i in enumerate(ims): m.paste(i,(k%c*800,k//c*h))
m.save(o)

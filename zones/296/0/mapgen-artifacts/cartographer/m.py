import sys
from PIL import Image
out=sys.argv[1]; ims=[Image.open(p).convert('RGB') for p in sys.argv[2:]]
w=int(__import__("os").environ.get("W",700)); ims=[i.resize((w,int(i.height*w/i.width))) for i in ims]
h=max(i.height for i in ims); c=int(__import__("os").environ.get("C",2)); r=-(-len(ims)//c)
s=Image.new('RGB',(c*w,r*h))
for k,i in enumerate(ims): s.paste(i,((k%c)*w,(k//c)*h))
s.save(out)

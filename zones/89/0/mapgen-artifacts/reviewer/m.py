import sys
from PIL import Image
o=sys.argv[1];c=int(sys.argv[2]);I=[Image.open(p).convert('RGB') for p in sys.argv[3:]]
w=max(i.width for i in I);h=max(i.height for i in I);r=-(-len(I)//c)
m=Image.new('RGB',(w*c,h*r))
for k,i in enumerate(I): m.paste(i,(k%c*w,k//c*h))
m.save(o)

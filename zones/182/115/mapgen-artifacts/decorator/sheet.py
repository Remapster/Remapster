import sys
from PIL import Image
o=sys.argv[1]; ims=[Image.open(p).convert('RGB') for p in sys.argv[3:]]; n=int(sys.argv[2])
w=max(i.width for i in ims);h=max(i.height for i in ims)
s=Image.new('RGB',(w*n,h*((len(ims)+n-1)//n)))
for k,i in enumerate(ims): s.paste(i,(w*(k%n),h*(k//n)))
s.save(o)

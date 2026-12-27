import sys
from PIL import Image
out=sys.argv[1]; ims=[Image.open(p).convert('RGB') for p in sys.argv[2:]]
c=2; w=max(i.width for i in ims); h=max(i.height for i in ims); r=(len(ims)+1)//2
s=Image.new('RGB',(w*c,h*r))
for k,i in enumerate(ims): s.paste(i,(w*(k%2),h*(k//2)))
s.save(out)

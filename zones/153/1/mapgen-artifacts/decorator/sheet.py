import sys
from PIL import Image
out=sys.argv[1];n=int(sys.argv[2]);im=[Image.open(p).convert('RGB') for p in sys.argv[3:]]
w=max(i.width for i in im);h=max(i.height for i in im)
s=Image.new('RGB',(w*n,h*((len(im)+n-1)//n)))
for k,i in enumerate(im): s.paste(i,(k%n*w,k//n*h))
s.save(out)

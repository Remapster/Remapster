import sys
from PIL import Image
fs=sys.argv[3:];c=int(sys.argv[2])
im=[Image.open(f).convert('RGB') for f in fs]
w,h=max(i.width for i in im),max(i.height for i in im)
o=Image.new('RGB',(w*c,h*((len(im)+c-1)//c)))
for n,i in enumerate(im): o.paste(i,((n%c)*w,(n//c)*h))
o.save(sys.argv[1])

import sys
from PIL import Image
fs=sys.argv[3:];n=int(sys.argv[2]);im=[Image.open(f).convert('RGB') for f in fs]
w,h=im[0].size
o=Image.new('RGB',(w*n,h*((len(im)+n-1)//n)))
for i,x in enumerate(im):o.paste(x,(i%n*w,i//n*h))
o.save(sys.argv[1])

import sys
from PIL import Image
n=sys.argv[2:]
im=[Image.open(p).convert('RGB').resize((800,600)) for p in n]
s=Image.new('RGB',(1600,600*((len(im)+1)//2)))
for i,a in enumerate(im): s.paste(a,(800*(i%2),600*(i//2)))
s.save(sys.argv[1])

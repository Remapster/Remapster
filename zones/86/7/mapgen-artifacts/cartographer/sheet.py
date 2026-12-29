import sys
from PIL import Image
fs=sys.argv[2:]
im=[Image.open(f).convert('RGB') for f in fs]
W=max(i.width for i in im);H=max(i.height for i in im)
s=Image.new('RGB',(W*2,H*((len(im)+1)//2)))
for n,i in enumerate(im): s.paste(i,(n%2*W,n//2*H))
s.save(sys.argv[1])

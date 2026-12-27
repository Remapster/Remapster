import sys
from PIL import Image
out,*f=sys.argv[1:]
ims=[Image.open(x).convert('RGB') for x in f]
s=Image.new('RGB',(max(i.width for i in ims),sum(i.height for i in ims)));y=0
for i in ims: s.paste(i,(0,y));y+=i.height
s.save(out)

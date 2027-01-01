import sys
from PIL import Image
ims=[Image.open(f).convert('RGB') for f in sys.argv[2:]]
o=Image.new('RGB',(sum(i.width+20 for i in ims),max(i.height for i in ims)),'white');x=0
for i in ims: o.paste(i,(x,0)); x+=i.width+20
o.save(sys.argv[1])

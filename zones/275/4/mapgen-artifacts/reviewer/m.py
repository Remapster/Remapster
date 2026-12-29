import sys
from PIL import Image
fs=sys.argv[2:]
ims=[Image.open(f).convert('RGB') for f in fs]
w=max(i.width for i in ims);h=max(i.height for i in ims)
o=Image.new('RGB',(w*3,h*((len(ims)+2)//3)))
for k,i in enumerate(ims):o.paste(i,((k%3)*w,(k//3)*h))
o.save(sys.argv[1])

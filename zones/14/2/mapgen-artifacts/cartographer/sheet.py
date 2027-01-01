import sys
from PIL import Image
o=sys.argv[1]; ims=[Image.open(p).convert('RGB').resize((768,576)) for p in sys.argv[2:]]
W=Image.new('RGB',(768*2,576*((len(ims)+1)//2)))
for i,m in enumerate(ims): W.paste(m,(768*(i%2),576*(i//2)))
W.save(o)

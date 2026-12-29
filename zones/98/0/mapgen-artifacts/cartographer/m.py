import sys
from PIL import Image
o=sys.argv[1];fs=sys.argv[2:]
ims=[Image.open(f).convert('RGB').resize((800,600)) for f in fs]
W=Image.new('RGB',(1600,600*((len(ims)+1)//2)))
for i,m in enumerate(ims):W.paste(m,(800*(i%2),600*(i//2)))
W.save(o)

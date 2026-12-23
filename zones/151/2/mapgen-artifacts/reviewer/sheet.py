import sys
from PIL import Image
ims=[Image.open(f).convert('RGB').resize((768,576)) for f in sys.argv[2:]]
s=Image.new('RGB',(1536,576*((len(ims)+1)//2)))
for i,m in enumerate(ims): s.paste(m,(768*(i%2),576*(i//2)))
s.save(sys.argv[1])

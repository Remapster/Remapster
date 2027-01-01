import sys
from PIL import Image
out=sys.argv[1]; ims=[Image.open(p).convert('RGB').resize((700,525)) for p in sys.argv[2:]]
s=Image.new('RGB',(1400,525*((len(ims)+1)//2)))
for i,m in enumerate(ims): s.paste(m,(700*(i%2),525*(i//2)))
s.save(out)

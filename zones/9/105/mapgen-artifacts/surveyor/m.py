import sys
from PIL import Image
fs=sys.argv[2:]
ims=[Image.open(f).convert('RGB').resize((700,525)) for f in fs]
o=Image.new('RGB',(1400,525*((len(ims)+1)//2)))
for i,m in enumerate(ims):o.paste(m,(i%2*700,i//2*525))
o.save(sys.argv[1])

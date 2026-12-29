import sys
from PIL import Image
ims=[Image.open(p).convert('RGB').resize((640,480)) for p in sys.argv[2:]]
c=3; r=(len(ims)+c-1)//c
o=Image.new('RGB',(640*c,480*r))
for i,m in enumerate(ims): o.paste(m,(640*(i%c),480*(i//c)))
o.save(sys.argv[1])

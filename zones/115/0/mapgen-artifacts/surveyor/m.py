import sys
from PIL import Image
o=sys.argv[1]; ims=[Image.open(p).convert('RGB').resize((640,640)) for p in sys.argv[2:]]
n=3; W=Image.new('RGB',(640*n,640*((len(ims)+n-1)//n)))
for i,m in enumerate(ims): W.paste(m,(i%n*640,i//n*640))
W.save(o)

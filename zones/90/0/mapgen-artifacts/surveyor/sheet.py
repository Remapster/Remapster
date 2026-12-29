import sys
from PIL import Image
a=[Image.open(f).convert('RGB').resize((768,576)) for f in sys.argv[2:]]
W=Image.new('RGB',(1536,576*((len(a)+1)//2)))
for i,x in enumerate(a): W.paste(x,(i%2*768,i//2*576))
W.save(sys.argv[1])

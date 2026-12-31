import sys
from PIL import Image
o,c=sys.argv[1],int(sys.argv[2]);I=[Image.open(f).convert('RGB') for f in sys.argv[3:]]
w=max(i.width for i in I);h=max(i.height for i in I)
S=Image.new('RGB',(w*c,h*-(-len(I)//c)))
for n,i in enumerate(I):S.paste(i,(n%c*w,n//c*h))
S.save(o)

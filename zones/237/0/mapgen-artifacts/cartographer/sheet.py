import sys
from PIL import Image
o=sys.argv[1];ims=[Image.open(p).convert('RGB') for p in sys.argv[2:]]
w=max(i.width for i in ims);h=max(i.height for i in ims);n=len(ims);c=3 if n>4 else 2
r=(n+c-1)//c;S=Image.new('RGB',(w*c,h*r))
for k,i in enumerate(ims):S.paste(i,(k%c*w,k//c*h))
S.thumbnail((2000,2000));S.save(o)

import sys
from PIL import Image
out,cols,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3])
ims=[Image.open(p).convert('RGB') for p in sys.argv[4:]]
ims=[i.resize((w,i.height*w//i.width)) for i in ims]
h=max(i.height for i in ims);r=(len(ims)+cols-1)//cols
s=Image.new('RGB',(cols*w,r*h))
for k,i in enumerate(ims): s.paste(i,(k%cols*w,k//cols*h))
s.save(out)

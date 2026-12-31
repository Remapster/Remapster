from PIL import Image
import sys
p,o=sys.argv[1],sys.argv[2]; b=[int(v) for v in sys.argv[3:7]]; s=int(sys.argv[7])
i=Image.open(p).convert("RGB"); print(i.size); c=i.crop(b); c.resize((c.width*s,c.height*s)).save(o)

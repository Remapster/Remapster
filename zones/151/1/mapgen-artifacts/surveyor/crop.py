import sys
from PIL import Image
im=Image.open(sys.argv[1]); print(im.size)
s=im.size[0]/1268
im.crop([int(v*s) for v in (420,520,800,820)]).resize((1520,1200)).save(sys.argv[2])

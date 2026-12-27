import sys
from PIL import Image
f,x0,y0,x1,y1,z,o=sys.argv[1:8]
im=Image.open(f); X0,Y0=560,660; k=2
b=[int((int(v)-d)*k) for v,d in zip((x0,y0,x1,y1),(X0,Y0,X0,Y0))]
im.crop(b).resize(((b[2]-b[0])*int(z)//k,(b[3]-b[1])*int(z)//k)).save(o)

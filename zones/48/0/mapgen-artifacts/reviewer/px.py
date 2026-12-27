import sys,glob
from PIL import Image
f=sys.argv[1]; x0,y0,z=map(float,sys.argv[2:5])
im=Image.open(f).convert('RGB')
for y in (655,680,692,704,716,722,740):
    print(y,[im.getpixel((int((x-x0)*z),int((y-y0)*z))) for x in (1465,1480,1495,1510,1530,1560)])

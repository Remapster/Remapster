import json,sys,glob
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGB'); print(im.size)
x0,y0,z=map(float,sys.argv[2:5])
for a in sys.argv[5:]:
    x,y=map(float,a.split(',')); print(a,'#%02x%02x%02x'%im.getpixel((int((x-x0)*z),int((y-y0)*z))))

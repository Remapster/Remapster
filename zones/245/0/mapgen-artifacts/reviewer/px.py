import sys
from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for a in sys.argv[1:]:
    x,y=map(int,a.split(',')); print(a,'%02x%02x%02x'%im.getpixel((x-64,y-64)))

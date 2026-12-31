import math
from PIL import Image
im=Image.open('views/arena-cover-0-0-512.png').convert('RGB')
# picture: map unit 0 at px 34, 512 at 1234
s=1200/512; c=34+256*s
def last(a,t):
    r=170.0
    while r>0:
        x,y=c+r*s*math.cos(a),c+r*s*math.sin(a)
        p=im.getpixel((round(x),round(y)))
        if t(p): return r
        r-=.2
print([(d,round(last(math.radians(d),lambda p:p[1]>150 and p[0]<70 and p[2]<100),1)) for d in range(0,360,5)])

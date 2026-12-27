import sys,re
import numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageDraw
U0,V0=432,336
x0,y0,x1,y1=map(int,sys.argv[1:5]);z=6
base=Image.open('scratch/base.png').convert('RGB').resize(((x1-x0)*z,(y1-y0)*z))
dr=ImageDraw.Draw(base)
for d in re.findall(r' d="([^"]+)"',open('walls.svg').read()):
    for sub in d.split('M')[1:]:
        p=[((float(a)-x0)*z,(float(b)-y0)*z) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        dr.line(p,fill=(255,0,255),width=2)
a=np.array(base)
for fn,col in zip(sys.argv[5:],[(255,0,0),(255,255,0),(0,255,255)]):
    c=np.load(fn)[(y0-V0)*4:(y1-V0)*4,(x0-U0)*4:(x1-U0)*4]
    b=np.array(Image.fromarray(c).resize(base.size)); e=b^nd.binary_erosion(b,iterations=3); a[e]=col
Image.fromarray(a).save('scratch/ov.png')

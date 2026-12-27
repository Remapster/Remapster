import re,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
im=np.array(Image.open('heightmap.field.webp').resize((2048,2048),0)).astype(float)
print([im[1000,480,c] for c in range(4)],[im[620,1400,c] for c in range(4)])
h=-87.95+im[...,0]*1.1173
d=re.search(r'id="floor-1"[^>]* d="([^"]+)"',open('out/drawing.svg').read())[1]
m=Image.new('1',(2048,2048))
D=ImageDraw.Draw(m)
from shapely.geometry import Polygon
acc=np.zeros((2048,2048),bool)
for r in d.split('Z'):
    p=[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',r)]
    if len(p)>2:
        t=Image.new('1',(2048,2048));ImageDraw.Draw(t).polygon(p,fill=1);acc^=np.array(t)
h=nd.gaussian_filter(h,1.5)
g=np.where(acc,h,-999)
R=22
mx=nd.maximum_filter(np.where(acc,h,-999),25)
pk=np.argwhere((g==mx)&acc&nd.binary_erosion(acc,iterations=12))
for y,x in pk:
    vals=[]
    for a in np.arange(0,2*np.pi,np.pi/8):
        best=0
        for r in range(4,32,2):
            yy,xx=int(y+r*np.sin(a)),int(x+r*np.cos(a))
            if not acc[yy,xx]: break
            best=max(best,h[y,x]-h[yy,xx])
        vals.append(best)
    if sorted(vals)[4]>2.5: print(x,y,round(h[y,x],1),'drop q25',round(sorted(vals)[4],1),'min',round(min(vals),1),'max',round(max(vals),1))

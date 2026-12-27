import re,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
s=open('drawing.svg').read()
im=Image.open('heightmap.tunnels.webp'); a=np.asarray(im); print(a.shape,a.dtype,a[2624,3400],a[2700,2020])
m=Image.new('L',(4096,4096)); d=ImageDraw.Draw(m)
for x in re.findall(r'data-layer="floor-L\d" d="M([^"Z]*)',s):
    d.polygon([tuple(2*float(v) for v in p.split(',')) for p in x.replace('L','').split()],fill=1)
m=np.asarray(m)>0
h=a[...,0].astype(float)*(28.95+32.15)/255-32.15
h=nd.median_filter(h,5)
# slope over 3px baseline
g=np.hypot((np.roll(h,-6,1)-np.roll(h,6,1))/6,(np.roll(h,-6,0)-np.roll(h,6,0))/6)
r=nd.maximum_filter(h,13)-nd.minimum_filter(h,13)
k=m&(g>.12)&(g<.7)&(r<4)
k=nd.binary_opening(k,iterations=2)
l,n=nd.label(k)
for i,o in enumerate(nd.find_objects(l),1):
    c=(l[o]==i).sum()/4
    if c>12:
        hh=h[o][l[o]==i]; print([o[1].start//2,o[0].start//2,o[1].stop//2,o[0].stop//2],int(c),hh.min().round(1),hh.max().round(1))

import numpy as np, json
from PIL import Image
from scipy import ndimage as nd
a=np.array(Image.open('heightmap.L0.webp').convert('RGBA'))
print(a.shape,json.load(open('heightmap.L0.json')))
g=a[...,3]==0
print('nothing px',g.mean())
s=2048/a.shape[1]
g=nd.binary_closing(g,iterations=1)
l,n=nd.label(g,np.ones((3,3)))
for i,o in enumerate(nd.find_objects(l),1):
    m=l[o]==i; f=nd.binary_fill_holes(m)
    y,x=o
    w,h=(x.stop-x.start)*s,(y.stop-y.start)*s
    if f.sum()*s*s>=30 and w<80 and h<80: print([x.start*s,y.start*s,x.stop*s,y.stop*s],'area px2',f.sum()*s*s,'yalm2 %.1f'%(f.sum()*s*s/10.24))

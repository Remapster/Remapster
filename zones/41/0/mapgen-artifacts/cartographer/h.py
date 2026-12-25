import json,re
import numpy as np
from PIL import Image, ImageDraw
im=Image.open('heightmap.field.webp'); print(im.mode,im.size)
s=open('out/drawing.svg').read()
d=re.search(r'id="floor-1"[^>]* d="([^"]*)"',s)[1]
k=im.size[0]/2048
m=Image.new('L',im.size,0); dr=ImageDraw.Draw(m)
for i,sub in enumerate(d.split('Z')[:-1]):
    pts=[tuple(float(v)*k for v in p.split(',')) for p in re.findall(r'[\d.]+,[\d.]+',sub)]
    dr.polygon(pts,fill=0 if i else 1)
a=np.asarray(im); mk=np.asarray(m)>0
meta=json.load(open('heightmap.field.json')); print(meta)
if a.ndim==3:
    print([np.percentile(a[...,c][mk],[1,5,25,50,75,95]) for c in range(a.shape[2])])

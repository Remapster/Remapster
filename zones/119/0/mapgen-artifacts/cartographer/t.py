import re,numpy as np
from PIL import Image
im=np.array(Image.open('heightmap.land.webp'));A=im[...,3]; print(im[4000,4000],im[4100,3000],[int(im[...,k].max()) for k in range(4)])
import json; json.dump(1,open('scratch/x.json','w'))
for m in re.finditer(r'<path id="(wall-t\w+)"([^>]*?) d="([^"]+)"',open('walls.svg').read()):
    pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m[3])]
    L=sum(((a[0]-b[0])**2+(a[1]-b[1])**2)**.5 for a,b in zip(pts,pts[1:]))
    x=[p[0] for p in pts];y=[p[1] for p in pts]
    if L<20: continue
    if (640<min(x) and max(x)<1310 and 990<min(y) and max(y)<1290) or (580<min(x) and max(x)<770 and 930<min(y) and max(y)<985):
        h=re.search(r'data-h="([^"]+)"',m[2])[1]; t=re.search(r'data-trace="(\w+)"',m[2])[1]
        if L>170 and 'x' in t: continue
        print(m[1],t,h,round(L),m[3])

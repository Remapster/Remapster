from PIL import Image
import numpy as np, json
from scipy import ndimage as N
from PIL import ImageDraw
import re
a=np.array(Image.open('heightmap.ground.webp'))
v=a[...,0].astype(float); h=(v-0)*0.1608-8.95; h[a[...,3]==0]=np.nan
print(np.nanpercentile(h,[1,50,99,100]))
d=open('drawing.svg').read()
yy,xx=np.mgrid[0:2048,0:2048];P=np.c_[xx.ravel(),yy.ravel()]
for m in re.finditer(r'<path id="(floor-[1357])"[^>]* d="(M[^Z]*)Z',d):
    pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m[2])]
    x0,y0=map(int,np.min(pts,0));x1,y1=map(int,np.max(pts,0))
    M=Image.new('L',(2048,2048));ImageDraw.Draw(M).polygon(pts,fill=1)
    ins=np.array(M)[y0:y1,x0:x1]>0
    H=h[y0:y1,x0:x1]; hi=(np.nan_to_num(H,nan=-9)>0.8)&ins
    L,n=N.label(hi,np.ones((3,3)))
    print(m[1],n)
    for i,s in enumerate(N.find_objects(L),1):
        k=L[s]==i
        if k.sum()<6: continue
        cy,cx=N.center_of_mass(L==i)
        print('  (%d,%d) %dx%d area %d top %.1f'%(cx+x0,cy+y0,k.shape[1],k.shape[0],k.sum(),np.nanmax(H[s][k])))

# Thin straight raised lines in the height map that have no drawn wall along them.
import re
import numpy as np
from PIL import Image
from scipy import ndimage as nd
Image.MAX_IMAGE_PIXELS=None
a=np.asarray(Image.open('heightmap.field.webp'))
print('sample',a[5400,3400],a[4000,4000], [len(np.unique(a[::16,::16,c])) for c in range(4)])
import colorsys
x0,y0,x1,y1=[4*v for v in (420,480,1560,1860)]
h=a[y0:y1,x0:x1,0].astype(np.float32)
base=nd.median_filter(h,size=13)
m=(h-base)>=2
m=nd.binary_closing(m,iterations=2)
lab,n=nd.label(m,np.ones((3,3)))
svg=open('out/drawing.svg').read()
pts=[]
for d in re.findall(r'data-layer="walls" d="([^"]+)"',svg):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',d)]
    for (ax,ay),(bx,by) in zip(p,p[1:]):
        k=int(max(abs(ax-bx),abs(ay-by)))+1
        pts+= [(ax+(bx-ax)*t/k,ay+(by-ay)*t/k) for t in range(k+1)]
P=np.array(pts)
for i,s in enumerate(nd.find_objects(lab),1):
    ys,xs=np.nonzero(lab[s]==i)
    if len(xs)<25: continue
    X=(xs+s[1].start+x0)/4; Y=(ys+s[0].start+y0)/4
    c=np.array([X.mean(),Y.mean()]); Q=np.c_[X,Y]-c
    w,v=np.linalg.eigh(np.cov(Q.T)); u=v[:,1]; t=Q@u; L=np.ptp(t); W=np.ptp(Q@v[:,0])
    if L<8 or W>2.2: continue
    e1=c+u*t.min(); e2=c+u*t.max()
    dist=np.hypot(*(P-c).T).min()
    print('NEW ' if dist>3 else 'near',e1.round(1),e2.round(1),'len',round(L,1),'wid',round(W,1),'d',round(dist,1))

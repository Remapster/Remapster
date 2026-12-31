# free-standing spots inside the drawn floor that are steep or have no height (px of the map)
import numpy as np, re
from PIL import Image
from collections import deque
im=np.array(Image.open('heightmap.L0.webp'));print(im.shape,im.dtype)
x0,y0,x1,y1=640,840,1360,1240
s=2
a=im[y0*s:y1*s,x0*s:x1*s]
print('alpha',np.unique(a[...,3])[:5]); 
v=a[...,3]>0
rg=a[...,0].astype(int)*256+a[...,1]
for (x,y) in((1140,1020),(1080,1020),(1132,1055)): print(x,y,a[(y-y0)*s,(x-x0)*s])
bad=~v
# close by 2 cells so that the specks on a rock's top join it
def dil(m,n):
    for _ in range(n):
        q=m.copy();q[1:]|=m[:-1];q[:-1]|=m[1:];q[:,1:]|=m[:,:-1];q[:,:-1]|=m[:,1:];m=q
    return m
c=~dil(~dil(bad,3),3)
H,W=c.shape;seen=np.zeros_like(c)
for i in range(H):
    for j in range(W):
        if c[i,j] and not seen[i,j]:
            Q=deque([(i,j)]);seen[i,j]=1;P=[]
            while Q:
                p,q=Q.popleft();P.append((p,q))
                for r,t in((p+1,q),(p-1,q),(p,q+1),(p,q-1)):
                    if 0<=r<H and 0<=t<W and c[r,t] and not seen[r,t]: seen[r,t]=1;Q.append((r,t))
            P=np.array(P);y,x=P.min(0);Y,X=P.max(0)
            w,h=(X-x+1)/s,(Y-y+1)/s
            if max(w,h)>=7 and max(w,h)<60: print(f'box {x0+x/s:.0f},{y0+y/s:.0f} {x0+X/s:.0f},{y0+Y/s:.0f} size {w:.0f}x{h:.0f} area {len(P)/4:.0f}px2')

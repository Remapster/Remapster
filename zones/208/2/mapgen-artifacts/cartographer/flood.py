import numpy as np
from PIL import Image
from collections import deque
a=np.array(Image.open('heightmap.L0.webp')).astype(float)
h=-18.926+a[...,0]*(30.5+18.926)/255
h[a[...,3]==0]=np.nan
print('encoding sample',a[1386,570],a[1386,596])
# climb test: rise over a 3 px run in 8 directions
def run(n,start,goal,box,deg):
  x0,y0,x1,y1=box;lim=np.tan(np.radians(deg))
  seen={start:None};q=deque([start])
  while q:
    x,y=q.popleft()
    if goal(x,y):
      p=[];c=(x,y)
      while c: p.append(c);c=seen[c]
      return p[::-1]
    for dx in(-1,0,1):
      for dy in(-1,0,1):
        k=(x+dx,y+dy)
        if k in seen or not(x0<=k[0]<x1 and y0<=k[1]<y1):continue
        if np.isnan(h[k[1],k[0]]):continue
        X,Y=x+3*dx,y+3*dy
        d=np.hypot(dx,dy)
        r=h[Y,X]-h[y,x]
        if np.isnan(r) : r=(h[k[1],k[0]]-h[y,x])*3
        if r/(3*d/3.2)>lim+.0:continue
        seen[k]=(x,y);q.append(k)
for deg in(40,45,48,50,53,56):
  p=run('E',(600,1396),lambda x,y:x<=580 or y<=1350,(560,1340,660,1440),deg)
  print('E-11',deg,p and [c for c in p if 583<c[0]<600][::3])
  p=run('M',(1654,1180),lambda x,y:y>=1212 or x<=1604,(1596,1130,1690,1216),deg)
  print('M-9',deg,p and [c for c in p if 1188<c[1]<1210][::3])

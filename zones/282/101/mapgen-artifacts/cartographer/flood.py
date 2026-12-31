import numpy as np
from collections import deque
from PIL import Image,ImageFilter
h=np.load('scratch/h.npy')*0.12-9.45
# gradient over +-3 px (0.75 yalm)
k=3
gx=(np.roll(h,-k,1)-np.roll(h,k,1))/(2*k/8);gy=(np.roll(h,-k,0)-np.roll(h,k,0))/(2*k/8)
s=np.hypot(gx,gy)
ok=s<=1.08
seen=np.zeros_like(ok);q=deque([(1200,1200)]);seen[1200,1200]=1
while q:
  y,x=q.popleft()
  for a,b in((1,0),(-1,0),(0,1),(0,-1)):
    Y,X=y+a,x+b
    if 440<=Y<1610 and 440<=X<1610 and ok[Y,X] and not seen[Y,X]: seen[Y,X]=1;q.append((Y,X))
img=np.zeros(h.shape+(3,),np.uint8)
img[ok]=(200,80,60); img[seen]=(90,170,90); img[~ok]=(20,20,20)
c=(400,400,1650,1650)
Image.fromarray(img).crop((440,540,1610,1580)).save('scratch/flood.png')
Image.fromarray(img).crop((850,860,1130,1200)).resize((1120,1360),0).save('scratch/flood2.png')

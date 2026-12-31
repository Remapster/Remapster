import numpy as np
from PIL import Image
from collections import deque
h=np.asarray(Image.open('heightmap.street.webp').convert('RGBA')).astype(float)[:,:,0]*(38.3/255)-20.57
for lim in(0.35,0.5,0.65):
    seen=np.zeros(h.shape,bool);seen[700,1330]=1;q=deque([(700,1330)])
    ok=lambda a,b:h[b]>-20 and abs(h[b]-h[a])<=lim
    while q:
        y,x=q.popleft()
        for dy,dx in((4,0),(-4,0),(0,4),(0,-4)):
            n=(y+dy,x+dx)
            # rise over 4 px
            if not(0<=n[0]<2048 and 0<=n[1]<2048) or seen[n]:continue
            if ok((y,x),n):seen[n]=1;q.append(n)
    print('limit',lim)
    for name,x0,y0,x1,y1 in(('K-4 shelf',1338,506,1378,580),('K-5/K-6 shelf',1366,628,1398,768)):
        print(name,'x from',x0)
        for y in range(y0-y0%4,y1,8):print(y,''.join('#' if seen[y,x] else '.' if h[y,x]>-20 else ' ' for x in range(x0-x0%4+2,x1,4)))

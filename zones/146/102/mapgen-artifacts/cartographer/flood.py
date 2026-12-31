from PIL import Image
import numpy as np
from collections import deque
a=np.asarray(Image.open('heightmap.canyon.webp'))[...,0].astype(float)
h=-125.1+a/255*28.3
print(h[700,740],h[895,1240])
x0,y0,x1,y1=540,380,1500,1780
g=h[y0:y1,x0:x1]; p=np.pad(g,3,mode='edge'); sm=np.mean([p[3+dy:p.shape[0]-3+dy,3+dx:p.shape[1]-3+dx] for dy in(-1,0,1) for dx in(-1,0,1)],axis=0)
gy,gx=np.gradient(sm,2)  # spacing below
gy=(np.roll(sm,-2,0)-np.roll(sm,2,0))/4*12; gx=(np.roll(sm,-2,1)-np.roll(sm,2,1))/4*12
deg=np.degrees(np.arctan(np.hypot(gx,gy)))
for lim in (45,50,55):
    ok=deg<lim; s=np.zeros(ok.shape,bool); q=deque([(640-y0,750-x0)]); s[q[0]]=1
    while q:
        y,x=q.popleft()
        for b,c in((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
            if 0<=b<ok.shape[0] and 0<=c<ok.shape[1] and ok[b,c] and not s[b,c]: s[b,c]=1;q.append((b,c))
    print(lim,s.sum(),{n:bool(s[y-y0,x-x0]) for n,(x,y) in dict(sw=(655,712),sw2=(690,712),swN=(645,655),ne=(1285,612),wl=(1172,1190),swb=(1215,1600)).items()})
    im=np.asarray(Image.open('texturemap.canyon.webp').convert('RGB'))[y0:y1,x0:x1].copy(); im[s]=im[s]//2+np.array([0,120,0],dtype=np.uint8)
    Image.fromarray(im).crop((40,60,800,420)).resize((1520,720)).save(f'views/flood{lim}.png')

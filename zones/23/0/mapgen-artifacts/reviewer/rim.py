import re
from PIL import Image, ImageDraw
import numpy as np
from collections import deque
im=Image.open('heightmap.arena.webp').convert('RGBA'); a=np.array(im); print(a.shape,[a[935,x] for x in (900,930,1000)])
g=a[...,3]>0
d=open('drawing.svg').read()
m=re.search(r'id="floor-1".*?d="([^"]+)"',d).group(1)
pts=[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m)]
f=Image.new('L',(2048,2048)); ImageDraw.Draw(f).polygon(pts,fill=1)
for n in ('floor-2','floor-4'):
    m=re.search(r'id="%s".*?d="([^"]+)"'%n,d).group(1)
    ImageDraw.Draw(f).polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',m)],fill=1)
f=np.array(f)>0
box=np.zeros_like(f); box[800:1250,840:1210]=1
for name,x in (('floor, no ground',f&~g&box),('ground, no floor',g&~f&box)):
    s=np.zeros_like(x); print(name,x.sum()); out=[]
    for y0,x0 in zip(*np.nonzero(x)):
        if s[y0,x0]: continue
        q=deque([(y0,x0)]); s[y0,x0]=1; c=[]
        while q:
            y,z=q.popleft(); c.append((y,z))
            for j,k in ((y+1,z),(y-1,z),(y,z+1),(y,z-1)):
                if x[j,k] and not s[j,k]: s[j,k]=1; q.append((j,k))
        c=np.array(c); out.append((len(c),c[:,1].min(),c[:,0].min(),c[:,1].max(),c[:,0].max()))
    for o in sorted(out,reverse=True)[:9]: print(*o)
for y in range(960,1090,8):
    r=np.nonzero(f[y,900:1150])[0]; print(y,'floor',900+r.min(),900+r.max(),'ground',900+np.nonzero(g[y,900:1150])[0].min(),900+np.nonzero(g[y,900:1150])[0].max())

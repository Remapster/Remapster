import re,numpy as np
from PIL import Image,ImageDraw
a=np.asarray(Image.open('heightmap.street.webp').convert('RGBA')).astype(float)
h=a[:,:,0]*(38.3/255)-20.57
d=re.search(r'id="floor-1".*? d="([^"]+)"',open('drawing.svg').read()).group(1)
pts=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)]
m=Image.new('L',(2048,2048));dr=ImageDraw.Draw(m);dr.polygon(pts,fill=255);dr.rectangle([670,465,865,600],fill=0)
dr.line(pts+[pts[0]],fill=0,width=16)
m=np.asarray(m)>0
# rise within a 4 px window along x, y and diagonals
g=np.zeros_like(h)
for dx,dy in((3,0),(0,3),(2,2),(2,-2)):
    s=np.abs(np.roll(h,(-dy,-dx),(0,1))-h)
    s=np.maximum(s,np.roll(s,(dy,dx),(0,1))); g=np.maximum(g,s)
from collections import deque
for T in(0.75,1.0):
    b=(g>=T)&m; seen=np.zeros_like(b)
    print('rise >=',T,'yalm in 3 px')
    for y,x in zip(*np.nonzero(b)):
        if seen[y,x]:continue
        q=deque([(y,x)]);seen[y,x]=1;c=[]
        while q:
            p=q.popleft();c.append(p)
            for i in(-2,-1,0,1,2):
                for j in(-2,-1,0,1,2):
                    n=(p[0]+i,p[1]+j)
                    if b[n] and not seen[n]:seen[n]=1;q.append(n)
        if len(c)<12:continue
        ys=[p[0] for p in c];xs=[p[1] for p in c]
        print(' box',min(xs),min(ys),max(xs),max(ys),'px',len(c),'max %.2f'%max(g[p] for p in c),'length yalm %.1f'%(np.hypot(max(xs)-min(xs),max(ys)-min(ys))/13.6))

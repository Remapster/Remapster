import numpy as np
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import LineString,Polygon
t=np.asarray(Image.open('texturemap.arena.webp').convert('RGB')).astype(int)
s=t.sum(2)<600
s=nd.binary_opening(s,np.ones((13,13)))
s=np.pad(s,1)
# boundary tracing via edges
def trace(m):
    nxt={}
    ys,xs=np.nonzero(m)
    for y,x in zip(ys,xs):
        if not m[y-1,x]: nxt.setdefault((x,y),[]).append((x+1,y))
        if not m[y,x+1]: nxt.setdefault((x+1,y),[]).append((x+1,y+1))
        if not m[y+1,x]: nxt.setdefault((x+1,y+1),[]).append((x,y+1))
        if not m[y,x-1]: nxt.setdefault((x,y+1),[]).append((x,y))
    while nxt:
        a=next(iter(nxt)); r=[a]; p=a
        while True:
            q=nxt[p].pop()
            if not nxt[p]: del nxt[p]
            r.append(q); p=q
            if p==a: break
        yield r
for r in trace(s):
    P=Polygon(r)
    if P.area<100: continue
    print(int(P.area),' '.join('%d,%d'%(x-1,y-1) for x,y in P.simplify(3).exterior.coords))

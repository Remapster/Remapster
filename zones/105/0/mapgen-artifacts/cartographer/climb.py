# flood over the full-size heights: steps up of at most `slope` per yalm; from the downs up to the plateau
from PIL import Image
import numpy as np
from collections import deque
a=np.asarray(Image.open('heightmap.L0.webp')).astype(float)
H=np.where(a[...,3]>0,-26.912+a[...,0]/255*(73.973+26.912),np.nan)
x0,y0,x1,y1=470,530,900,900
h=H[y0*4:y1*4,x0*4:x1*4]
# mean over 1 px, holes bad
n=h.reshape(y1-y0,4,x1-x0,4); g=np.nanmean(n,(1,3)); bad=np.isnan(n).mean((1,3))>0
for deg in (40,50,55):
    lim=np.tan(np.radians(deg))*1.25+.2
    seen=np.zeros(g.shape,bool);q=deque([(800-y0,850-x0-10)]);seen[q[0]]=1
    while q:
        y,x=q.popleft()
        for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
            v,u=y+dy,x+dx
            if 0<=v<g.shape[0] and 0<=u<g.shape[1] and not seen[v,u] and not bad[v,u] and g[v,u]-g[y,x]<=lim: seen[v,u]=1;q.append((v,u))
    print(deg,{p:bool(seen[p[1]-y0,p[0]-x0]) for p in((700,740),(700,600),(560,690),(800,630),(740,770))})

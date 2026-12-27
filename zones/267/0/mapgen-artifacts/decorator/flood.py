# flood across the ice ledge on the height map, climb limit in yalm, falls allowed
import json,numpy as np
from PIL import Image
from collections import deque
Image.MAX_IMAGE_PIXELS=None
j=json.load(open('heightmap.drifts.json'));a=np.array(Image.open('heightmap.drifts.webp'));print(a.shape,j.get('size'))
s=a.shape[1]/2048
lo,hi=j['height']['min'],j['height']['max']
x0,x1,y0,y1=[int(v*s) for v in(1270,1390,860,1000)]
c=a[y0:y1,x0:x1];z=lo+c[...,0].astype(float)/255*(hi-lo);ok=c[...,-1]>0 if a.shape[2]==4 else np.ones(z.shape,bool)
def run(st,climb):
    seen=np.zeros(z.shape,bool);q=deque([st]);seen[st]=1
    while q:
        y,x=q.popleft()
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            Y,X=y+dy,x+dx
            if 0<=Y<z.shape[0] and 0<=X<z.shape[1] and ok[Y,X] and not seen[Y,X] and z[Y,X]-z[y,x]<=climb: seen[Y,X]=1;q.append((Y,X))
    return seen
N=(int((875-860)*s),int((1325-1270)*s));S=(int((980-860)*s),int((1325-1270)*s))
for c in(.45,.6,.9,1.0,1.3,1.7,2.2): print(c,'N->S',run(N,c)[S],'S->N',run(S,c)[N])

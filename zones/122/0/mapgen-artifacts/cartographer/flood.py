import sys,json; sys.path.insert(0,'.')
import numpy as np, measure as M
from collections import deque
from PIL import Image, ImageDraw
T=['undercrofts','galleries','grounds','top']
hs=[]
for t in T:
    r=M.heights(t,0,480,1040,1500)
    if isinstance(r,tuple): print(t,[getattr(x,'shape',x) for x in r]); r=r[0]
    hs.append(np.array(r,float))
h=np.stack(hs); print(h.shape,np.nanmin(h),np.nanmax(h))
np.save('scratch/h.npy',h)
d=json.load(open('walkable.geojson'))
H,W=h.shape[1:]; k=W/1040
ok=np.zeros(h.shape,bool)
for f in d['features']:
    lo,hi=f['properties']['h'];g=f['geometry'];ps=[g['coordinates']] if g['type']=='Polygon' else g['coordinates']
    for p in ps:
        m=Image.new('L',(W,H),0);dr=ImageDraw.Draw(m)
        for i,r in enumerate(p): dr.polygon([((x)*k,(y-480)*k) for x,y in r],fill=0 if i else 255,outline=255)
        m=np.array(m)>0
        ok|=m[None]&(h>lo-.6)&(h<hi+.6)
def flood(up,down,start):
    seen=np.zeros(ok.shape,bool);q=deque()
    x,y=int(start[0]*k),int((start[1]-480)*k)
    for t in range(4):
        if ok[t,y,x]: seen[t,y,x]=1;q.append((t,y,x))
    while q:
        t,y,x=q.popleft();a=h[t,y,x]
        for dy,dx in((0,0),(0,1),(1,0),(0,-1),(-1,0),(0,2),(2,0),(0,-2),(-2,0)):
            Y,X=y+dy,x+dx
            if not(0<=Y<H and 0<=X<W):continue
            for u in range(4):
                if ok[u,Y,X] and not seen[u,Y,X]:
                    b=h[u,Y,X]-a
                    if (abs(b)<.6 if (dy,dx)==(0,0) else -down<=b<=up): seen[u,Y,X]=1;q.append((u,Y,X))
    return seen
for nm,dn in(('walk',1.0),('drop',40)):
    s=flood(1.0,dn,(1024,1440)); im=np.full((H,W,3),255,np.uint8)
    for t in range(4):
        im[ok[t]&~s[t]]=(230,120,120)
    for t in range(4):
        v=s[t]; c=np.clip((h[t]+5)/33,0,1)
        im[v]=np.stack([60+c*180,170-c*60,220-c*200],-1)[v]
    Image.fromarray(im).save('scratch/reach_%s.png'%nm); print(nm,[int(s[t].sum()) for t in range(4)],[int(ok[t].sum()) for t in range(4)])
# shortest walk from the ruins to the 12-yalm terrace: where does it climb?
def path(start,goal):
    prev={};q=deque();x,y=int(start[0]),int(start[1]-480)
    for t in range(4):
        if ok[t,y,x]: prev[(t,y,x)]=None;q.append((t,y,x))
    while q:
        c=q.popleft();t,y,x=c
        if (x-goal[0])**2+(y+480-goal[1])**2<9 and abs(h[t,y,x]-12)<.5:
            o=[]
            while c: o.append(c);c=prev[c]
            return o[::-1]
        for dy,dx in((0,0),(0,1),(1,0),(0,-1),(-1,0)):
            Y,X=y+dy,x+dx
            if not(0<=Y<H and 0<=X<W):continue
            for u in range(4):
                if ok[u,Y,X] and (u,Y,X) not in prev:
                    b=h[u,Y,X]-h[t,y,x]
                    if abs(b)<=((.6) if dy==dx==0 else 1.0): prev[(u,Y,X)]=c;q.append((u,Y,X))
p=path((660,820),(720,640)); print(len(p or []))
for c in (p or [])[::12]: print(T[c[0]],c[2],c[1]+480,round(h[c],2))

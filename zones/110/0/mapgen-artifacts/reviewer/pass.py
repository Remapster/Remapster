import json,heapq,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from shapely.geometry import shape
im=Image.open('heightmap.field.webp')
def field(x0,y0,x1,y1):
    a=np.asarray(im.crop((x0*4,y0*4,x1*4,y1*4))).astype(float)
    return a
def H(box):
    a=field(*box); h=a[...,0]/255*132-42.03
    return h
a=field(590,1290,592,1330); print(a[::16,0])
def path(box,s,t,tag):
    h=gaussian_filter(H(box),2)     # quantisation out: 2 px = 0.6 yalm
    gy,gx=np.gradient(h,1/3.2); g=np.hypot(gx,gy)
    S=(int((s[1]-box[1])*4),int((s[0]-box[0])*4)); T=(int((t[1]-box[1])*4),int((t[0]-box[0])*4))
    best=np.full(h.shape,9e9); best[S]=g[S]; prev={}; q=[(g[S],S)]
    while q:
        c,p=heapq.heappop(q)
        if p==T: break
        if c>best[p]: continue
        for dy,dx in((1,0),(-1,0),(0,1),(0,-1)):
            n=(p[0]+dy,p[1]+dx)
            if 0<=n[0]<h.shape[0] and 0<=n[1]<h.shape[1]:
                k=max(c,g[n])
                if k<best[n]: best[n]=k; prev[n]=p; heapq.heappush(q,(k,n))
    p=T; w=T
    while p in prev:
        if g[p]>g[w]: w=p
        p=prev[p]
    print(tag,'gentlest crossing: max slope %.2f (%.0f deg) at %.1f,%.1f'%(best[T],np.degrees(np.arctan(best[T])),w[1]/4+box[0],w[0]/4+box[1]))
path((540,1260,660,1360),(600,1280),(585,1345),'basin')
path((740,940,880,1060),(850,1000),(770,1030),'t20cd0')
path((640,1070,740,1160),(710,1130),(650,1130),'ledge-1')
path((770,1100,960,1230),(900,1120),(850,1170),'ledge-2')

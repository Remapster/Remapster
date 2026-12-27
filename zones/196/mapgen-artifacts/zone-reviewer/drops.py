from PIL import Image
import numpy as np, json
from collections import deque
def load(m):
    a=np.array(Image.open(f'maps/{m}/heightmap.mine.webp')).astype(int)
    j=json.load(open(f'maps/{m}/heightmap.mine.json'))
    h=np.where(a[...,3]>0, j['height']['min']+a[...,0]*j['range']['yalm_per_step'], np.nan)
    return h
for m,boxes in {17:[(910,845,1075,1000)],15:[(1115,722,1260,878),(735,655,880,812),(730,920,880,1130),(1180,930,1255,1065)]}.items():
    h=load(m)
    for b in boxes:
        x0,y0,x1,y1=[v*2 for v in b]
        s=h[y0:y1,x0:x1]
        d=np.zeros(s.shape)
        for dy,dx in((3,0),(0,3)):
            t=np.abs(s[dy:,dx:]-s[:s.shape[0]-dy,:s.shape[1]-dx]); t=np.nan_to_num(t)
            d[:t.shape[0],:t.shape[1]]=np.maximum(d[:t.shape[0],:t.shape[1]],np.where(t<3.2,t,0))
        k=d>=1.6
        seen=np.zeros(k.shape,bool)
        out=[]
        for y,x in zip(*np.nonzero(k)):
            if seen[y,x]: continue
            q=deque([(y,x)]);seen[y,x]=1;c=[]
            while q:
                p=q.popleft();c.append(p)
                for i in(-1,0,1):
                    for l in(-1,0,1):
                        a,e=p[0]+i,p[1]+l
                        if 0<=a<k.shape[0] and 0<=e<k.shape[1] and k[a,e] and not seen[a,e]: seen[a,e]=1;q.append((a,e))
            c=np.array(c)
            w=max(np.ptp(c[:,0]),np.ptp(c[:,1]))/2
            if w>=12: out.append((round(w),[int(b[0]+c[:,1].min()/2),int(b[1]+c[:,0].min()/2),int(b[0]+c[:,1].max()/2),int(b[1]+c[:,0].max()/2)],round(float(np.median(d[c[:,0],c[:,1]])),1)))
        print(m,b,sorted(out,reverse=True))

import json,heapq,numpy as np
from scipy.ndimage import uniform_filter
for n,crest,rows in (('N',[1006,1007,1008,1009,1010,1011,1012],1120),('E',list(range(1099,1106)),1152),('S',list(range(1012,1053)),1312)):
    d=json.load(open('scratch/g%s.json'%n))
    k=[x for x in d if x not in('box','step','u','v')]
    if n=='N': print(k,str(d[k[0]])[:200])
    h=d[k[0]]
    while isinstance(h,dict): h=next(iter(h.values()))
    h=np.array(h,float); u0,v0=d['u'][0],d['v'][0]
    for w in (1,3):
        g=uniform_filter(h,w) if w>1 else h
        gy,gx=np.gradient(g,1.25); s=np.degrees(np.arctan(np.hypot(gx,gy)))
        for side,start in (('north',0),('south',h.shape[0]-1)):
            best={};q=[(s[start,j],start,j) for j in range(h.shape[1])]
            while q:
                c,i,j=heapq.heappop(q)
                if (i,j) in best: continue
                best[i,j]=c
                for a in(-1,0,1):
                    for b in(-1,0,1):
                        y,x=i+a,j+b
                        if 0<=y<h.shape[0] and 0<=x<h.shape[1] and (y,x) not in best: heapq.heappush(q,(max(c,s[y,x]),y,x))
            r=int(rows-v0); print(n,'smooth',w,side,min((round(best[r,int(c-u0)],1),c,h[r,int(c-u0)]) for c in crest))

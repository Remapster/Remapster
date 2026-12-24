import numpy as np
from scipy import ndimage as nd
f=np.load('views/h.npy').astype(float);m=np.load('views/m.npy')
s=nd.gaussian_filter(np.where(np.isfinite(f),f,0),1.2)
for x in list(range(576,1250,12)):
    c=s[900*2:1100*2,x*2]; ok=nd.binary_closing(m[900*2:1100*2,x*2],iterations=6)
    top=bot=None
    for i in range(len(c)):
        if c[i]<6.7 and i>10 and ok[i] : top=900+i/2;break
    if top is None: print(x,'-');continue
    j=int((top-900)*2)
    while j<len(c)-1 and c[j]>1.2: j+=1
    b=900+j/2; w=(b-top)*1.25
    print(x,'top',top,'bot',b,'ratio 1:%.1f'%(w/5.5), 'max slope %.1f'%(-np.gradient(c)[max(0,j-60):j+4].min()*2/1.25))
# streaks
lab,n=nd.label(nd.binary_closing(m,iterations=5)&~m)
from pickle import dump
out=[]
for i,sl in enumerate(nd.find_objects(lab)):
    y,x=np.nonzero(lab[sl]==i+1); y=(y+sl[0].start)/2; x=(x+sl[1].start)/2
    if max(np.ptp(x),np.ptp(y))<14: continue
    if not(560<x.mean()<1260 and 780<y.mean()<1110): continue
    horiz=np.ptp(x)>np.ptp(y); a,b=(x,y) if horiz else (y,x)
    k=np.arange(a.min(),a.max()+.1,3); P=[]
    for q in k:
        t=abs(a-q)<=1.5
        if t.any(): P.append((q,b[t].mean()) if horiz else (b[t].mean(),q))
    from shapely import LineString
    L=LineString(P).simplify(1.3) if len(P)>1 else None
    if L: print(i,len(x),[tuple(round(v) for v in p) for p in L.coords])

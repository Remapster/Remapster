import re,numpy as np, shapely
from scipy import ndimage as nd
f=np.load('scratch/h.npy')[2::4,2::4]; m=np.load('scratch/mask.npy')[2::4,2::4]
g=np.where(np.isfinite(f)&m,f,np.nan); w=np.isfinite(g).astype(float)
h=nd.gaussian_filter(np.where(w>0,g,0),2)/np.maximum(nd.gaussian_filter(w,2),1e-6)
# prominence by fill-from-edge on -h: closed summits inside floor
seen=[]
for lv in np.arange(-80,110,1.0):
    lab,n=nd.label((h>lv)&m)
    for i,sl in enumerate(nd.find_objects(lab),1):
        r=lab[sl]==i
        if r.sum()<60 or r.sum()>12000: continue
        p=h[sl][r].max()-lv
        if p<5: continue
        # not touching the wall
        big=np.zeros_like(m); big[sl]=r
        if (nd.binary_dilation(big,iterations=2)&~m).any(): continue
        rad=(r.sum()/np.pi)**.5
        cy,cx=np.argwhere(big).mean(0); seen.append((round(cx+432),round(cy+336),int(r.sum()),round(p,1),round(p/(rad*1.25),2),lv))
for s in seen: print(s)

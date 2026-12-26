import sys; sys.path.insert(0,'.')
import measure as M, numpy as np
from scipy import ndimage as nd
f,k,o=(M.heights('island',560,560,1400,1420)+(None,None))[:3]
print(f.shape,k,o)
sea=np.isfinite(f)&(f<-1.0)
r=int(4*k); y,x=np.ogrid[-r:r+1,-r:r+1]; b=x*x+y*y<=r*r
sea=nd.binary_closing(np.pad(sea,20),b); sea=nd.binary_opening(sea,b)[20:-20,20:-20]
g=M.mask_polygon(sea,k,o)
for p in sorted(getattr(g,'geoms',[g]),key=lambda p:-p.area):
    if p.area<150: continue
    q=p.simplify(1.8)
    print('EXT',round(p.area),' '.join(f'{round(a)},{round(b)}' for a,b in q.exterior.coords))
    for h in q.interiors: 
        print('  hole',' '.join(f'{round(a)},{round(b)}' for a,b in h.coords))

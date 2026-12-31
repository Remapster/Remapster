import numpy as np
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import Polygon
im=np.array(Image.open('heightmap.shrine.webp')); print(im.shape,im.dtype,im[1024,1300],im[925,1290],im[500,1300])
h=-112.9+im[...,0]/255*25.9; ok=im[...,3]>0
print(h[1024,1300])
def ring(m,s,tol):
    from shapely.geometry import box
    from shapely.ops import unary_union
    r=[]
    for y in range(m.shape[0]):
        d=np.flatnonzero(np.diff(np.r_[0,m[y].astype(int),0]))
        r+=[box(a,y,b,y+1) for a,b in zip(d[::2],d[1::2])]
    p=unary_union(r).simplify(tol); return [(int(x),int(y)) for x,y in p.exterior.coords]
for lim in (-102.7,-102.0):
    m=ok&(h<lim); m=nd.binary_closing(m,iterations=5) ; m[:, :480]=0
    # keep closing from swallowing the void
    m&=ok
    l,n=nd.label(m); m=nd.binary_fill_holes(l==l[1024,1300]); m=nd.binary_opening(m,iterations=8)
    try: print(lim,ring(m,0,5))
    except ImportError: print('no cv2',lim); 
np.save('scratch/h.npy',np.where(ok,h,np.nan))

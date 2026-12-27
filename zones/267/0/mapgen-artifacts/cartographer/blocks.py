import numpy as np, shapely
from PIL import Image; Image.MAX_IMAGE_PIXELS=None
from scipy import ndimage as nd
from shapely.geometry import Point,box
from shapely.ops import unary_union
from shapely.affinity import affine_transform
def polys(mask,ox,oy):
    bs=[]
    for y in range(mask.shape[0]):
        d=np.diff(np.concatenate([[0],mask[y].astype(int),[0]])); s=np.where(d==1)[0]; e=np.where(d==-1)[0]
        bs+=[box((ox+a)/4,(oy+y)/4,(ox+b)/4,(oy+y+1)/4) for a,b in zip(s,e)]
    return unary_union(bs)
def find(F):
    """raised snow blocks at the foot of the rock: a step of over 1 yalm all along their front"""
    im=np.asarray(Image.open('heightmap.drifts.webp'))
    x0,y0,x1,y1=[int(v*4) for v in (700,680,1440,1480)]
    a=im[y0:y1,x0:x1]; h=-82.05+a[...,0]/255*108.2; h[a[...,3]==0]=np.nan
    yy,xx=np.mgrid[y0:y1,x0:x1]
    ins=shapely.contains_xy(F,(xx+.5)/4,(yy+.5)/4)
    up=nd.maximum_filter(np.nan_to_num(h,nan=-999),3); dn=nd.minimum_filter(np.nan_to_num(h,nan=999),3)
    step=(up-dn>1.3)
    lab,n=nd.label(ins&~step&~np.isnan(h))
    sz=np.bincount(lab.ravel()); out=[]
    for i,sl in enumerate(nd.find_objects(lab),1):
        A=sz[i]/16
        if A<4 or A>260: continue
        m=lab[sl]==i; H=np.nanmedian(h[sl][m])
        s=tuple(slice(max(0,q.start-8),q.stop+8) for q in sl)
        ring=nd.binary_dilation(lab[s]==i,iterations=6)&(lab[s]>0)&(lab[s]!=i)
        if not ring.any(): continue
        big=ring&(sz[lab[s]]>260*16)
        if not big.any(): continue
        d=H-np.median(h[s][big])
        c=polys(m,x0+sl[1].start,y0+sl[0].start)
        out.append((round(A),round(float(d),1),c))
    return out
if __name__=='__main__':
    import sys; sys.path.insert(0,'scratch')
    from build import F0
    for A,d,c in sorted(find(F0),key=lambda t:-t[0]): print(A,d,[round(v) for v in c.bounds],round(c.distance(F0.boundary),1))

# first look: clean floor and block shapes from the height map
import numpy as np, pickle
from scipy.ndimage import label
from shapely.geometry import box
from shapely.ops import unary_union
H=np.load('scratch/H.npy')
def poly(M):
    # runs per row -> boxes, in px
    bs=[];prev={}
    for y in range(M.shape[0]):
        r=np.flatnonzero(np.diff(np.concatenate([[0],M[y].astype(int),[0]])))
        cur={}
        for a,b in zip(r[::2],r[1::2]):
            cur[(a,b)]=prev.pop((a,b),y)
        for (a,b),s in prev.items(): bs.append(box(a/2,s/2,b/2,y/2))
        prev=cur
    for (a,b),s in prev.items(): bs.append(box(a/2,s/2,b/2,M.shape[0]/2))
    return unary_union(bs)
def parts(g): return list(g.geoms) if hasattr(g,'geoms') else [g]
F=H>0.3; B=H>-90
f=poly(F); b=poly(B)
pickle.dump((f,b),open('scratch/vec.pkl','wb'))
fo=f.buffer(1.6,join_style=2).buffer(-3.2,join_style=2).buffer(1.6,join_style=2)
P=[p for p in parts(fo) if p.area>60]
print(len(parts(f)),len(P),len(parts(b)))
for p in P: print([round(v,1) for v in p.bounds],round(p.area),len(p.exterior.coords),[ (round(i.length),[round(v) for v in i.bounds]) for i in p.interiors][:8])

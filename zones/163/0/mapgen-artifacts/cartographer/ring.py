import numpy as np
from scipy import ndimage as n
from shapely.geometry import box
from shapely.ops import unary_union
f=np.load('scratch/f.npy'); f=n.binary_dilation(f,iterations=2)
R=[]
for y in range(460,1600):
    d=np.diff(np.r_[0,f[y].astype(int),0]); 
    for x0,x1 in zip(np.where(d==1)[0],np.where(d==-1)[0]): R.append(box(x0,y,x1,y+1))
p=unary_union(R)
if p.geom_type!='Polygon': p=max(p.geoms,key=lambda g:g.area)
q=p.simplify(3.2)
print('ext',' '.join('%d,%d'%c for c in q.exterior.coords))
for i in p.interiors:
    from shapely.geometry import Polygon
    g=Polygon(i); s=g.simplify(2.2)
    print('hole',round(g.area),' '.join('%d,%d'%c for c in s.exterior.coords))

from PIL import Image; import numpy as np
from scipy import ndimage as nd
from shapely.geometry import box
from shapely.ops import unary_union
a=np.array(Image.open('heightmap.arena.webp')).astype(int)
v=a[...,0]; print(v[900,1100],a[900,1100],a[800,1150])
base=v[900,1100]
m=(abs(v-base)<=1)&(a[...,3]>0)
m[:705]=False; m[:,1240:]=False
l,n=nd.label(m); k=l==l[900,1100]
k=nd.binary_opening(k,iterations=3)
rs=[]
for y in range(700,1270):
    r=k[y]; d=np.flatnonzero(np.diff(np.r_[0,r.astype(int),0]))
    rs+= [box(p,y,q,y+1) for p,q in zip(d[::2],d[1::2])]
g=unary_union(rs)
g=max(getattr(g,'geoms',[g]),key=lambda q:q.area).simplify(1.6)
print([(round(x),round(y)) for x,y in g.exterior.coords])
for i in g.interiors: print('hole',[(round(x),round(y)) for x,y in i.coords])

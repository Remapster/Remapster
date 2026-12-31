import numpy as np
from scipy import ndimage as nd
import measure,inspect
R=np.load('scratch/R.npy')
R=nd.binary_fill_holes(R)
k=lambda r:np.hypot(*np.mgrid[-r:r+1,-r:r+1])<=r
P=np.pad(R,40)
P=nd.binary_closing(P,k(18)); P=nd.binary_opening(P,k(14)); R=P[40:-40,40:-40]
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
rows=[]
for y in range(0,2048):
    d=np.diff(np.r_[0,R[y].astype(int),0]);
    for a,b in zip(np.where(d==1)[0],np.where(d==-1)[0]): rows.append(box(a,y,b,y+1))
g=unary_union(rows).buffer(0).simplify(5)
g=max(getattr(g,'geoms',[g]),key=lambda q:q.area)
print(g.area/400,len(g.exterior.coords),len(g.interiors))
print([(int(x),int(y)) for x,y in g.exterior.coords])

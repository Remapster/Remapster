import sys,numpy as np
sys.path.insert(0,'.')
import measure
from scipy import ndimage as nd
from shapely.geometry import Polygon,LineString,box
from shapely.ops import split,unary_union
r8=np.load('scratch/r0.8.npy'); r1=np.load('scratch/r1.0.npy'); H=np.load('scratch/H.npy')
def poly(m):
    ys,xs=np.nonzero(m); 
    # runs per row -> boxes
    b=[]
    d=np.diff(np.pad(m.astype(np.int8),((0,0),(1,1))),axis=1)
    for y in np.unique(ys):
        for a,e in zip(np.nonzero(d[y]==1)[0],np.nonzero(d[y]==-1)[0]): b.append(box(a,y,e,y+1))
    return unary_union(b)
V=poly(r8)
V=V.union(Polygon([(800,692),(812,700),(866,706),(866,752),(800,755)]))
SE=Polygon([(1292,1171),(1287,1190),(1290,1230),(1290,1590),(1490,1590),(1490,1171)])
SW=Polygon([(726,1177),(737,1192),(735,1290),(600,1290),(600,1177)])
arena=V.difference(SE).difference(SW)
def big(g): return max(g.geoms,key=lambda p:p.area) if hasattr(g,'geoms') else g
def smooth(p,r,e):
    p=big(p.buffer(r).buffer(-2*r).buffer(r)); 
    return p,p.simplify(e)
a,A=smooth(arena,2.5,1.3)
print('arena',a.area/10.24,len(A.exterior.coords),[ (Polygon(i).area/10.24,Polygon(i).centroid.coords[0]) for i in a.interiors])
def rd(c): 
    o=[]
    for x,y in c:
        q=(round(x),round(y))
        if not o or o[-1]!=q:o.append(q)
    return o
print('A',rd(A.exterior.coords))
for i in A.interiors:
    if Polygon(i).area>150: print('H',rd(i.coords))
T=poly(r1)
for n,z in(('SE',SE),('SW',SW)):
    g=T.intersection(z); t,S=smooth(g,2.5,1.2); print(n,rd(S.exterior.coords),len(t.interiors))

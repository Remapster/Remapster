import json,numpy as np
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import shape,box,Polygon
from shapely.ops import unary_union
import glob
p=glob.glob('views/texture.island-576-560-1420-1420-x2.png')[0]
a=np.asarray(Image.open(p).convert('RGB')).astype(int)
emp=(abs(a-np.array([250,248,240])).sum(2)<12); emp[-22:,:]=True
def poly(m):
    bs=[]
    for y in range(m.shape[0]):
        r=np.flatnonzero(np.diff(np.r_[0,m[y].astype(int),0]))
        bs+=[box(576+s/2,560+y/2,576+e/2,560+(y+1)/2) for s,e in zip(r[::2],r[1::2])]
    return unary_union(bs)
cov=nd.binary_opening(~emp,iterations=1)
P=poly(cov)
for g in getattr(P,'geoms',[P]):
    if g.area>300:
        s=g.simplify(1.6); print('COV',round(g.area),[round(v) for v in g.bounds]); print(' '.join('%d,%d'%(round(x),round(y)) for x,y in s.exterior.coords))
r,g,b=a[...,0],a[...,1],a[...,2]
gr=(r>b+15)&(g>b+15)&(g>50)
l,n=nd.label(nd.binary_opening(gr,iterations=2))
for i,s in enumerate(nd.find_objects(l)):
    m=l==i+1
    if m.sum()<60: continue
    q=poly(nd.binary_fill_holes(m)).simplify(.8)
    if q.geom_type!='Polygon': q=max(q.geoms,key=lambda z:z.area)
    if q.area<1500: print('ISLE',round(q.area),[round(v) for v in q.bounds],' '.join('%d,%d'%(round(x),round(y)) for x,y in q.exterior.coords))
print('=====HOLES')
for g in getattr(P,'geoms',[P]):
    for h in g.interiors:
        q=Polygon(h)
        if q.area>100: print(round(q.area),[round(v) for v in q.bounds],' '.join('%d,%d'%(round(x),round(y)) for x,y in q.simplify(1.6).exterior.coords))

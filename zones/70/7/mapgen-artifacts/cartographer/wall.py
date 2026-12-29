import json,re,numpy as np,shapely
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import Polygon,LineString,box,Point,MultiPolygon
from shapely.ops import unary_union,linemerge
a=np.array(Image.open('heightmap.track.webp')).astype(float)
h=-28+a[...,0]/255*111.5; ok=a[...,3]>0
def disk(r):
    y,x=np.mgrid[-r:r+1,-r:r+1];return x*x+y*y<=r*r+.5
def smooth(m,r):
    m=nd.binary_closing(np.pad(m,20),disk(r));m=nd.binary_opening(m,disk(r));return m[20:-20,20:-20]
def poly(m,tol):  # largest component to simplified polygon
    rows=[]
    for y in range(m.shape[0]):
        d=np.flatnonzero(np.diff(np.r_[0,m[y].astype(int),0]))
        rows+= [box(s,y,e,y+1) for s,e in zip(d[::2],d[1::2])]
    g=unary_union(rows)
    if g.geom_type=='MultiPolygon': g=max(g.geoms,key=lambda q:q.area)
    return Polygon(g.exterior,[i for i in g.interiors if Polygon(i).area>20000]).simplify(tol)
def comp(m,u,v):
    l,_=nd.label(m);return l==l[v,u]
# walkable ground: over the lake, under the foot of the rock walls, or the pits
g=ok&(h<3)&(h>-21)
g[1150:1230,728:1033]=False; g[1309:1430,728:1033]=False; g[1060:1138,1415:1458]=False
g[:660,:]&=False                      # land north of the ridge apart
g=nd.binary_closing(g,disk(3))        # slivers beside the pits
g[962:1000,:331]=False
R=comp(smooth(g,3),880,1280)
low=ok&(h<-4)&(h>-14); low[1060:1138,1415:1458]=False
Rp=poly(R,2.2)
print('R',len(Rp.exterior.coords),Rp.bounds)
pits=[]
for u,v in ((1490,1190),(1600,1270)):
    P=comp(smooth(low,3),u,v)
    P[:, :]=P
    T=nd.binary_opening(R&~nd.binary_dilation(P,disk(3)),disk(7))
    E=nd.binary_dilation(P,disk(16))&~T&nd.binary_dilation(R,disk(4))
    # keep the pit edge on the track side
    E&=nd.binary_dilation(P,disk(14))
    pits.append(poly(smooth(E,3),2))
    print('pit',pits[-1].bounds,len(pits[-1].exterior.coords))
json.dump({'R':shapely.to_wkt(Rp),'pits':[shapely.to_wkt(p) for p in pits]},open('scratch/raw.json','w'))
from PIL import ImageDraw
im=Image.open('views/b/walls.track-900-700-1924-1504-x1.png').convert('RGB')
im2=Image.open('views/a/walls.track-0-480-1024-1504-x1.png').convert('RGB')
for i,o,n in ((im,(900,700),'b'),(im2,(0,480),'a')):
    d=ImageDraw.Draw(i)
    for p,c in [(Rp,'cyan')]+[(q,'yellow') for q in pits]:
        d.line([(x-o[0],y-o[1]) for x,y in p.exterior.coords],fill=c,width=2)
    i.save(f'scratch/o_{n}.png')

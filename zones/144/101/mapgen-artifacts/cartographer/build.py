import json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import Polygon, LineString, Point, shape, box
from shapely.ops import unary_union, linemerge
S=2048
h=np.array(Image.open('heightmap.arena.webp')); al=h[...,3]>0; H=-8.94+h[...,0].astype(float)*28.1/255; H[~al]=20
t=Image.new('RGB',(4096,4096))
for r in(0,1):
    for c in(0,1): t.paste(Image.open(f'texturemap.arena.{r}_{c}.webp').convert('RGB'),(c*2048,r*2048))
L=np.array(t.resize((S,S),Image.BOX).filter(__import__('PIL.ImageFilter',fromlist=['x']).GaussianBlur(1.2)).convert('L')).astype(float)
def disk(r):
    y,x=np.ogrid[-r:r+1,-r:r+1]; return x*x+y*y<=r*r+.5
def polys(m,tol,mina=0):
    """mask -> polygons with px-edge boundary"""
    from shapely import box as B
    rects=[]
    for y in np.where(m.any(1))[0]:
        d=np.diff(np.r_[0,m[y].astype(int),0]); 
        rects+= [box(a,y,b,y+1) for a,b in zip(np.where(d==1)[0],np.where(d==-1)[0])]
    u=unary_union(rects); g=list(u.geoms) if hasattr(u,'geoms') else [u]
    o=[]
    for p in g:
        q=p.buffer(1.5).buffer(-3).buffer(1.5).simplify(tol)
        o+=[x for x in (q.geoms if hasattr(q,'geoms') else [q]) if x.area>max(mina,1)]
    return o
def rnd(P): 
    P=Polygon([(round(x),round(y)) for x,y in P.exterior.coords]); return P if P.is_valid else P.buffer(0)
# cave silhouette
sil=nd.binary_opening(nd.binary_fill_holes(al),disk(6)); 
cave=rnd(max(polys(nd.binary_erosion(sil,disk(5)),2.6),key=lambda p:p.area))
# platform crest + walkway (by hand: crest every 15 deg from the height map, parapets straight)
C=(1330,1027); rim=[]
for a in range(0,360,9):
    th=np.radians(a); rs=np.arange(188,222); 
    v=[H[int(round(C[1]+r*np.sin(th))),int(round(C[0]+r*np.cos(th)))] for r in rs]
    v=np.minimum(v,3.4); rim.append((a,rs[int(np.argmax(v))],round(float(max(v)),1)))
if __name__=='__main__':
    dark=(L<78)&al
    np.save('scratch/dark.npy',dark)
    Image.fromarray((dark*255).astype('uint8')).crop((860,560,1760,1460)).save('scratch/dark.png')
    print(len(cave.exterior.coords),cave.bounds)

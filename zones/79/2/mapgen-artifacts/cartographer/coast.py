# sea and land on the game map, parted at its coast line, from points set by hand (px of the 2048 map)
import numpy as np,json
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from shapely.geometry import box,Polygon
from shapely.ops import unary_union
exec(open('scratch/pts.py').read())
a=np.asarray(Image.open('gamemap.webp').convert('RGB')).astype(float).copy()
# take the grid lines out: x and y = 0 mod 32
for k in range(16,512,32):
    pass
s=nd.gaussian_filter(a.sum(2),.6)
prof=[(s[:, k]-(s[:,k-3]+s[:,k+3])/2).mean() for k in range(20,490)]
g=sorted(set(((k+20)%32) for k in np.argsort(prof)[:14]));print('grid mod',g)
for ax in (0,1):
    b=np.moveaxis(a,ax,0)
    for k in range(GRID,508,32):
        if k<6: continue
        for o in (-1,0,1): b[k+o]=(b[k-2]*(1-o)+b[k+2]*(1+o))/2 if 0 else (b[k-2]*(2-o)+b[k+2]*(2+o))/4
S=2
a=nd.zoom(a,(S,S,1),order=1)
R,B=a[...,0],a[...,2]; d=nd.gaussian_filter(a.sum(2),1.0)
dk=nd.gaussian_filter(a.sum(2),9)-d
bl=nd.gaussian_filter((a[...,1]+B)/2-R,1.5)
edge=np.hypot(*np.gradient(bl))
cost=np.clip(dk*3+40+edge*12,0,255).astype('uint8')
m=np.zeros(d.shape,'int16')
f=2048/d.shape[0]
for i,(P,v) in enumerate(((LAND,1),(SEA,2))):
    for x,y in P: m[int(y/f)-1:int(y/f)+1,int(x/f)-1:int(x/f)+1]=v
m[:26,:]=m[-26:,:]=0
r=nd.watershed_ift(cost,m,structure=np.ones((3,3)))
land=(r==1)
land=nd.gaussian_filter(land.astype(float),1.2)>.5
mk=Image.fromarray(land.astype('uint8')); dr=ImageDraw.Draw(mk)
for P,v in ((CUT,0),(ADD,1)):
    for q in P: dr.polygon([(x/f,y/f) for x,y in q],fill=v)
land=np.asarray(mk)>0
land[:,int(1984/f):]=0; land[:int(66/f)]=0
# outlines
from shapely.geometry import shape,MultiPolygon
rows=[]
lab=land
for y in range(lab.shape[0]):
    r=np.flatnonzero(np.diff(np.r_[0,lab[y].astype(int),0]))
    rows+= [box(x0*f,y*f,x1*f,(y+1)*f) for x0,x1 in zip(r[::2],r[1::2])]
u=unary_union(rows).buffer(1.2).buffer(-2.4).buffer(1.2)
gs=list(getattr(u,'geoms',[u])); out=[]
for g in gs:
    if g.area<45: print('small, left out',[round(v) for v in g.bounds]); continue
    g=g.simplify(1.8)
    for k,ring in enumerate([g.exterior,*g.interiors]):
        if k and Polygon(ring).area<150: print('lake left out',[round(v) for v in ring.bounds]);continue
        out.append([(round(x),round(y)) for x,y in ring.coords[:-1]])
json.dump(out,open('scratch/coast.json','w')); print(len(out),sum(map(len,out)))
np.save('scratch/land.npy',land)
im=Image.open('gamemap.webp').convert('RGB').resize((2048,2048),1)
o=np.asarray(im).copy(); L=np.kron(land,np.ones((2,2)))>0
e=L^nd.binary_erosion(L,iterations=1); o[e]=(220,0,0)
im=Image.open('gamemap.webp').convert('RGB').resize((2048,2048),1); dd=ImageDraw.Draw(im)
for q in out: dd.line([*q,q[0]],fill=(230,0,0),width=1)
im.crop((480,40,1240,1480)).save('scratch/c1.png'); im.crop((1230,40,2000,790)).resize((1540,1500)).save('scratch/c2.png'); im.crop((1230,680,2000,1700)).resize((1540,2040)).save('scratch/c3.png')

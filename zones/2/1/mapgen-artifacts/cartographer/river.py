import re, pickle, numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from shapely.geometry import *
from shapely.ops import unary_union, polygonize, linemerge
import shapely
src=open('drawing.svg').read()   # the last drawing, as given
el={}
for m in re.finditer(r'<path [^>]*?/>',src):
    t=m.group(0); i=re.search(r' id="([^"]+)"',t).group(1); d=re.search(r' d="([^"]+)"',t).group(1)
    subs=[]
    for s in d.split('M')[1:]:
        p=[tuple(map(int,q)) for q in re.findall(r'(-?\d+),(-?\d+)',s)]
        if 'Z' in s: p.append(p[0])
        subs.append(p)
    el[i]=subs
fl=lambda i: unary_union([Polygon(el[i][0])]).buffer(0)
land=unary_union([fl(f'floor-{k}') for k in (1,2,3,4,5,6)])
# old river from the old walls and the cut edges
ls=[LineString(p) for i,ss in el.items() if i.startswith('wall') and not i in('wall-40','wall-41','wall-42','wall-tc8454.1','wall-44','wall-45','wall-46','wall-47') for p in ss]
ls+=[LineString(c) for c in ([(1008,608),(1136,608)],[(1009,1440),(1056,1440),(1056,1424)],[(1456,1376),(1440,1376),(1440,1344),(1472,1344),(1472,1312)],[(1393,1536),(1424,1536)])]
polys=list(polygonize(unary_union(ls)))
old=unary_union([p for p in polys if any(p.contains(Point(q)) for q in((1050,800),(1000,1100),(1020,1260),(1310,1250),(1440,1180),(1400,1500)))])
print('old river',round(old.area),[round(v) for v in old.bounds])
shore=land.boundary.intersection(old.boundary.buffer(.01))
# the game map's water
a=np.asarray(Image.open('gamemap.webp').convert('RGB')).astype(float)
s=nd.gaussian_filter(a[...,1]-a[...,0],.6)
n=2048; c=(np.arange(n)+.5)/4-.5
S=nd.map_coordinates(s,np.meshgrid(c,c,indexing='ij'),order=1,mode='nearest')
M=S>-20
yy,xx=np.mgrid[0:n,0:n]
M&=(xx>870)&(xx<1580)&(yy>475)&(yy<1600)
def disk(r):
    y,x=np.mgrid[-r:r+1,-r:r+1]; return x*x+y*y<=r*r
def mask(g):
    im=Image.new('1',(n,n)); d=ImageDraw.Draw(im)
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon': continue
        d.polygon(list(p.exterior.coords),fill=1)
        for r in p.interiors: d.polygon(list(r.coords),fill=0)
    return np.array(im)
M=nd.binary_closing(M,disk(5))
# leader lines and arcs over the open water
for q in ([(945,770),(1000,770),(1000,850),(945,850)],[(925,1050),(1000,1050),(1000,1120),(925,1120)],[(1205,960),(1250,960),(1250,1010),(1215,1010)]):
    M|=mask(Polygon(q)) if q[0][0]!=1205 else False
M=nd.binary_opening(M,disk(3))
lab,k=nd.label(M); sz=nd.sum(M,lab,range(1,k+1)); print('pieces',sorted(sz)[-5:]); M=np.isin(lab,1+np.where(sz>3000)[0])
h,k=nd.label(~M); sz=nd.sum(~M,h,range(1,k+1)); M|=np.isin(h,1+np.where(sz<250)[0])
near=mask(old.intersection(shore.buffer(16)))
L=mask(land)
U=(M|near|L)
G=nd.gaussian_filter(nd.binary_dilation(U,disk(1)).astype(float),2)>.5
def poly(m):
    bs=[]
    for r in range(m.shape[0]):
        e=np.flatnonzero(np.diff(np.r_[0,m[r].astype(int),0]))
        for s,t in zip(e[::2],e[1::2]): bs.append(box(s,r,t,r+1))
    return unary_union(bs)
P=poly(G&~L).buffer(0)
pickle.dump((P,land,shore,old,el),open('scratch/river.pkl','wb'))
im=Image.open('views/gamemap-576-320-1728-1728-x1.png').convert('RGB').resize((2304,2816)); d=ImageDraw.Draw(im)
f=lambda c:[((x-576)*2,(y-320)*2) for x,y in c]
for p in getattr(P,'geoms',[P]):
    for r in [p.exterior,*p.interiors]: d.line(f(r.simplify(1.8).coords),fill=(200,0,0),width=2)
for p in getattr(land,'geoms',[land]): d.line(f(p.exterior.coords),fill=(0,0,200),width=2)
im.crop((560,280,2060,1440)).save('views/r1.png'); im.crop((560,1300,2060,2600)).save('views/r2.png')

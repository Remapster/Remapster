import json,sys,re,math
sys.path.insert(0,'.')
import numpy as np, shapely
from PIL import Image,ImageDraw
from scipy import ndimage as ni
from shapely.geometry import shape,Polygon,LineString,MultiLineString,Point,box
from shapely.ops import unary_union,linemerge
import measure
X0,Y0,X1,Y1=430,430,1620,1480; S=2
r=measure.heights('land',X0,Y0,X1,Y1)
print(type(r), [getattr(q,'shape',q) for q in r] if isinstance(r,tuple) else r.shape)
f=r[0] if isinstance(r,tuple) else r
k=round(f.shape[1]/(X1-X0)); f=f[::k//S,::k//S].astype(float)
H,W=f.shape; nod=~np.isfinite(f); h=np.where(nod,-99,f)
yy,xx=np.mgrid[0:H,0:W]; mx=X0+(xx+.5)/S; my=Y0+(yy+.5)/S
def rast(gs):
    im=Image.new('1',(W,H))
    for g in gs:
        for p in getattr(g,'geoms',[g]):
            t=Image.new('1',(W,H));d=ImageDraw.Draw(t)
            q=lambda c:[((x-X0)*S-.5,(y-Y0)*S-.5) for x,y in c.coords]
            d.polygon(q(p.exterior),fill=1)
            for i in p.interiors: d.polygon(q(i),fill=0)
            im.paste(1,(0,0),t)
    return np.array(im)
def disk(r):
    n=int(math.ceil(r*S)); a,b=np.mgrid[-n:n+1,-n:n+1]; return a*a+b*b<=(r*S)**2
dil=lambda m,r:ni.distance_transform_edt(~m)<=r*S
ero=lambda m,r:ni.distance_transform_edt(m)>r*S
clo=lambda m,r:ero(dil(m,r),r)
ope=lambda m,r:dil(ero(m,r),r)
feats=json.load(open('walkable.geojson'))['features']
gs=[shape(q['geometry']).buffer(0) for q in feats if q['properties']['piece'] not in (2,3,7,4)]
wk=rast(gs)
wk&=~((my<728)&(mx<763))          # the Shakrami tunnel, drawn on its own
inb=lambda a,b,c,d:(mx>=a)&(mx<c)&(my>=b)&(my<d)
bays=(inb(812,1160,886,1300)|inb(903,1090,1050,1300))&(my<1225+1.2*np.sin(mx/8))|inb(1286,806,1500,920)&(mx<1385+1.5*np.sin(my/8))
B=bays&(h<-5)&~nod
high=wk&~B&(h>-8)
A=clo(high,2.5)&~B
A|=(h>=-5)&(h<1.5)&dil(high,7)&(dil(h<-5,7)&~nod)&~B
lab,n=ni.label(~A); sz=ni.sum(~A,lab,range(n+1))[path]
for i in range(1,n+1):
    if sz[i]<100 or (inb(630,921,649,936)&(lab==i)).any() and sz[i]<200: A|=(lab==i)&~B
A=ope(A,1.0)&~B
l,n=ni.label(A); A=l==1+np.argmax(ni.sum(A,l,range(1,n+1)))
A&=~(inb(1140,1192,1210,1230))
for b in [(484,836,510,864),(544,836,574,864),(804,734,842,764),(898,736,928,762),(796,1008,896,1052),(1028,766,1064,802),(1150,1112,1176,1142)]:
    A|=dil(A,2.5)&inb(*b)&~B
A&=~inb(526,810,546,822)
lab,n=ni.label(~A); sz=ni.sum(~A,lab,range(n+1))[path]
for i in range(1,n+1):
    if sz[i]<100: A|=(lab==i)&~B
U=(h>=-5)&(h<3.5)&~nod&~dil(A|B,2.5)
U&=(my>524)&~((my>1397)&(mx>1000))
U=ope(clo(U,2),2.5)
l,n=ni.label(U); s=ni.sum(U,l,range(n+1))[path]
for i in range(1,n+1):
    if s[i]<500: U[l==i]=False
    else: print('U',round(s[i]),mx[l==i].min(),my[l==i].min(),mx[l==i].max(),my[l==i].max())
C=np.where(nod,0,np.where(h<-5,1,2))
C[ope(clo(C==2,2),1)&~nod]=2
C[U]=5;C[A]=3;C[B]=4
# little scraps take the class round them
for c in (0,1,2):
    l,n=ni.label(C==c); s=ni.sum(C==c,l,range(n+1))[path]
    for i in range(1,n+1):
        if s[i]<60:
            m=l==i; v=C[dil(m,1)&~m]; C[m]=np.bincount(v).argmax()
np.save('scratch/C.npy',C)
# label raster -> shared-edge coverage
cells={}
def polys(c):
    m=np.pad(C==c,1); out=[]
    rows=[]
    for y in range(1,H+1):
        d=np.flatnonzero(np.diff(m[y].astype(int)))
        for a,b in zip(d[::2],d[1::2]): rows.append(box(a,y-1,b,y))
    return unary_union(rows)
P=[];cls=[]
for c in range(6):
    g=polys(c)
    for p in getattr(g,'geoms',[g]): P.append(p);cls.append(c)
def node(ps):   # give both sides the same vertices
    return ps
allv=unary_union([p.boundary for p in P])
P=[shapely.snap(p,allv,0) for p in P]
from shapely import set_precision
full=[]
for p in P:   # vertex at every raster corner: edges match exactly
    full.append(shapely.segmentize(p,1.0))
sm=shapely.coverage_simplify(np.array(full),tolerance=10)
def px(g): return shapely.transform(g,lambda a:np.round(a/S+[X0,Y0]))
sm=[px(g).buffer(0) if False else px(g) for g in sm]
json.dump([[c,shapely.to_wkt(g)] for c,g in zip(cls,sm)],open('scratch/cov.json','w'))
print(len(sm),sum(shapely.get_num_coordinates(g) for g in sm))
im=np.array([[255,255,255],[120,140,180],[150,120,110],[240,211,150],[255,240,200],[190,220,150]],np.uint8)[C]
Image.fromarray(im).save('scratch/C.png')

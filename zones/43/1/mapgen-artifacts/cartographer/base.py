import json,numpy as np,shapely,pickle
from shapely.geometry import shape,box,Polygon,LineString,Point
from shapely.ops import unary_union
from PIL import Image,ImageDraw
from scipy import ndimage as nd
print(shapely.__version__,shapely.geos_version)
def H(t):
    m=json.load(open(f'heightmap.{t}.json'))['height'];im=Image.open(f'heightmap.{t}.webp');print(im.mode,im.size)
    a=np.asarray(im.convert('RGBA')).astype(float)[::2,::2]
    return np.where(a[...,3]>127,m['min']+a[...,0]/255*(m['max']-m['min']),np.nan)
F=H('field');C=H('caves');print(F[960,760],F[900,1060])
S=2048
def ras(g):
    im=Image.new('1',(S,S));d=ImageDraw.Draw(im)
    for p in getattr(g,'geoms',[g]):
        if p.geom_type!='Polygon' or p.is_empty: continue
        t=Image.new('1',(S,S));e=ImageDraw.Draw(t);e.polygon([(x,y) for x,y in p.exterior.coords],fill=1)
        for r in p.interiors:e.polygon(list(r.coords),fill=0)
        im=Image.fromarray(np.asarray(im)|np.asarray(t))
    return np.asarray(im).copy()
P={f['properties']['piece']:shape(f['geometry']).buffer(0) for f in json.load(open('walkable.geojson'))['features']}
def fill(g,a=110):
    return unary_union([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>a]) for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon'])
def bx(m,x0,y0,x1,y1):
    k=np.zeros_like(m);k[y0:y1,x0:x1]=m[y0:y1,x0:x1];return k
disk=lambda r:np.hypot(*np.mgrid[-r:r+1,-r:r+1])<=r+.3
r0=ras(fill(P[0]))
under=(F-C>3)&~np.isnan(C)
hid=(r0&under)
cave=nd.binary_opening(hid,disk(1))
G=r0&~cave
G[570:716,1085:1150]&=(np.nan_to_num(F,nan=99)>15)[570:716,1085:1150]   # basin and north tunnel out
for k in (2,4,17,20,21,24,32,37,23,16,8,5,13,14,15,19,26,27,28,29,30,31,33,34,35): G|=ras(fill(P[k]))
G|=ras(Polygon([(790,1205),(832,1205),(832,1240),(790,1240)]))&(~np.isnan(F))
river=(F<-1.6)
river=nd.binary_opening(nd.binary_closing(river,disk(2)),disk(1))
lab,n=nd.label(river);sz=nd.sum(river,lab,range(1,n+1))
print([(i+1,int(s),[ (q.start,q.stop) for q in o][::-1]) for i,(s,o) in enumerate(zip(sz,nd.find_objects(lab))) if s>30])
pl=unary_union([fill(P[k]) for k in (1,3,7,11,22,18)]).buffer(1).buffer(-1)
PL=ras(fill(pl)); PL[1031:,:1100]=0; PL[1040:]=0
PI=ras(fill(P[6]))
pickle.dump(dict(F=F,C=C,G=G,river=river,PL=PL,PI=PI,cave=cave,r0=r0),open('scratch/base.pkl','wb'))
im=np.full((S,S,3),255,np.uint8)
im[~np.isnan(F)]=(210,210,200);im[G]=(120,190,110);im[PL]=(230,140,60);im[PI]=(220,90,160);im[river]=(60,110,220);im[cave]=(120,60,140)
Image.fromarray(im[560:1560,540:1500]).resize((1920,2000),0).save('scratch/base.png')

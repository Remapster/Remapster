"""Draws the floorplan: outlines measured from the heights, cut and joined by the choices listed here."""
import sys,json,re; sys.path.insert(0,'.')
import numpy as np, measure, shapely
from shapely import Polygon,LineString,MultiPolygon,Point,box
from shapely.ops import unary_union,linemerge
from shapely.geometry import shape
from scipy import ndimage as nd
import xml.etree.ElementTree as ET
X0,Y0=416,448;K=2
z=np.load('scratch/f.npz');hs,sl,W=z['hs'],z['slope'],z['W'];ok=np.isfinite(hs)
disk=lambda r:(lambda y,x:x*x+y*y<=r*r)(*np.ogrid[-r:r+1,-r:r+1])
def rast(g):
    yy,xx=np.mgrid[0:hs.shape[0],0:hs.shape[1]]
    return shapely.contains_xy(g,X0+(xx+.5)/K,Y0+(yy+.5)/K)
def poly(m,s=3,tol=1.3,amin=70):
    m=nd.gaussian_filter(np.pad(m,8).astype(float),s)[8:-8,8:-8]>.5
    g=measure.mask_polygon(m,K,(X0,Y0)).simplify(tol)
    gs=getattr(g,'geoms',[g])
    return unary_union([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>amin]) for p in gs if p.area>amin])
def rnd(g): return shapely.set_precision(g,1)
fs=json.load(open('walkable.geojson'))['features']
H=[Polygon(r) for r in shape(fs[0]['geometry']).interiors]; H=[h for h in H if h.area>60]
RIV=[16,17,21,22,23,24,25,26,28,29,34,36,37,38,39,42]
riv=[H[i].buffer(-1.2).buffer(1.2) for i in RIV]
vend=Polygon([(1038,1519),(1045,1521),(1043,1542),(1048,1547),(1046,1555),(1035,1555),(1031,1547),(1036,1542)])
tend=Polygon([(1262,1453),(1268,1456),(1267,1478),(1272,1482),(1269,1490),(1259,1490),(1255,1484),(1260,1478)])
# --- land: gentle ground, plus the shore north of the lake and the lake itself
north=Polygon([(905,545),(1012,546),(1050,546),(1130,560),(1150,632),(1125,650),(900,650)])
Wn=W|rast(north)
lakebox=box(935,585,1145,762)
islet_h=-6.0
lake=ok&rast(lakebox)&~W&((hs<-6.0)|(sl<0))
lab,n=nd.label(lake);lake=lab==np.argmax(nd.sum(lake,lab,range(1,n+1)))+1
lakeP=poly(lake,3,1.2,60)
lakeP=max(getattr(lakeP,'geoms',[lakeP]),key=lambda g:g.area)
m=ok&Wn&(sl<38)
m=nd.binary_opening(m,disk(3))
water=unary_union([g for r in riv for g in getattr(r,'geoms',[r])]+[vend,tend])
fill=rast(unary_union([water.buffer(3),lakeP.buffer(4)]))|rast(box(919,694,944,714))
fill&=ok
m|=fill
m=nd.binary_closing(np.pad(m,20),disk(6))[20:-20,20:-20]
m=nd.binary_opening(m,disk(5))
m&=ok
# the white ridges and the outpost mound stay holes; the pits and posts go by size
lab,n=nd.label(m)
keep=np.isin(lab,[lab[(1000-Y0)*K,(850-X0)*K],lab[(670-Y0)*K,(860-X0)*K]]); m=keep&(lab>0)
land=poly(m,3,1.3,70)
json.dump({'land':shapely.to_wkt(land),'lake':shapely.to_wkt(lakeP),'riv':[shapely.to_wkt(r) for r in riv]},open('scratch/raw.json','w'))
print('land',[ (round(p.area),len(p.exterior.coords),[(round(Polygon(r).area),[round(v) for v in r.bounds]) for r in p.interiors]) for p in getattr(land,'geoms',[land])])
print('lake',round(lakeP.area),lakeP.bounds,[(round(Polygon(r).area),r.bounds) for r in lakeP.interiors])
for i,r in zip(RIV,riv): print(i,[ [round(v) for v in g.bounds] for g in getattr(r,'geoms',[r])])
from PIL import Image,ImageDraw
im=Image.new('RGB',(1280*2,1280*2),'white');d=ImageDraw.Draw(im)
P=lambda c:[((x-X0)*2,(y-Y0)*2) for x,y in c]
for p in getattr(land,'geoms',[land]):
    d.polygon(P(p.exterior.coords),fill=(235,205,140))
    for r in p.interiors:d.polygon(P(r.coords),fill='white')
    for r in [p.exterior,*p.interiors]:d.line(P(r.coords),fill=(80,30,0),width=4)
for g in [lakeP]+riv+[vend,tend]:
    for q in getattr(g,'geoms',[g]):
        d.polygon(P(q.exterior.coords),fill=(130,190,150),outline=(0,80,60))
        for r in q.interiors:d.polygon(P(r.coords),fill=(235,205,140))
im.resize((1800,1800)).save('scratch/raw.png')

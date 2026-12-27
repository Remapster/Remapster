import numpy as np
from PIL import Image
from scipy import ndimage as N
from shapely.geometry import box,Polygon
from shapely.ops import unary_union
im=np.asarray(Image.open('views/texture.halls-630-540-1390-1310-x4.png').convert('RGB')).astype(int)
m=(im[...,0]>200)&(im[...,1]>90)&(im[...,1]<190)&(im[...,2]<110)
m=N.binary_opening(m,iterations=2)
seeds={'c1':(1012,970),'ccres':(1003,1012),'c2':(980,1026),'c3':(980,1090),'c4':(1012,1078),'c5':(1015,1099),'w1':(684,1131),'w2':(659,1155),'n1':(1268,716),'ncres':(1275,750),'n3':(1325,748),'e1':(705,1275),'e2':(1148,1021),'e3':(1276,893),'e4':(1082,1148),'e5':(1157,769),'e6':(1350,577),'tw':(976,1210),'te':(1008,1210)}
lab,_=N.label(m)
for k,(x,y) in seeds.items():
    iy,ix=(y-540)*4,(x-630)*4
    w=lab[iy-12:iy+13,ix-12:ix+13]; v=w[w>0]
    if not len(v): print(k,'none');continue
    c=lab==np.bincount(v).argmax()
    ys,xs=np.where(c); area=c.sum()/16
    rows=[]
    for yy in range(ys.min(),ys.max()+1):
        r=np.flatnonzero(np.diff(np.r_[0,c[yy].astype(int),0]))
        rows+= [box(a,yy,b,yy+1) for a,b in zip(r[::2],r[1::2])]
    p=unary_union(rows)
    if p.geom_type!='Polygon': p=max(p.geoms,key=lambda g:g.area)
    q=Polygon(p.exterior).simplify(4)
    f=lambda r:' '.join(f'{round(630+a/4)},{round(540+b/4)}' for a,b in list(r.coords)[:-1])
    print(k,round(area),'|',f(q.exterior),'| holes',[(round(Polygon(h).area/16),round(630+Polygon(h).centroid.x/4),round(540+Polygon(h).centroid.y/4)) for h in p.interiors if Polygon(h).area>80])

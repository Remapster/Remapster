import numpy as np,math,json
from PIL import Image
a=np.asarray(Image.open('scratch/base.png').convert('L')).astype(int);b=np.asarray(Image.open('scratch/tmp.png').convert('L')).astype(int)
print(a.shape);k=a.shape[0]/2048
src=open('scratch/street.py').read().split("for typ,L,W")[0]
A0,B0=a,b
exec(src)
a,b=A0,B0
from scipy.spatial import cKDTree
def dens(g,out):
    if g.geom_type.startswith('Multi') or g.geom_type=='GeometryCollection':
        for q in g.geoms:dens(q,out)
    else:
        l=g.exterior if g.geom_type=='Polygon' else g
        for i in range(int(l.length)+1):
            p=l.interpolate(i);out.append((p.x,p.y))
P=[];
for _,g in hard:dens(g,P)
T=cKDTree(P)
polys=unary_union([g.buffer(0) for _,g in hard if g.geom_type=='Polygon'])
import shapely
for typ,cy in(('place',1792),('region',1664)):
    y0,y1=int((cy-40)*k),int((cy+40)*k);x0,x1=int(330*k),int(670*k)
    D=(a-b)[y0:y1,x0:x1]>25
    ys,xs=np.nonzero(D);u=(xs+x0)/k-500;v=(ys+y0)/k-cy
    print(typ,'ink',u.min(),u.max(),v.min(),v.max(),len(u))
    from scipy.ndimage import binary_erosion
    E=D&~binary_erosion(D);ys,xs=np.nonzero(E);u=(xs+x0)/k-500;v=(ys+y0)/k-cy
    r=[]
    for rot in np.arange(52,66,0.5):
        c,s=math.cos(math.radians(rot)),math.sin(math.radians(rot))
        px,py=u*c-v*s,u*s+v*c
        for x in range(850,935):
            for y in range(910,1050):
                d=T.query(np.c_[px[::6]+x,py[::6]+y])[0].min()
                if d<3:continue
                d=T.query(np.c_[px+x,py+y])[0].min()-1.5
                if d>0 :r.append((round(float(d),1),rot,x,y))
    r=[q for q in r if not (shapely.contains_xy(polys,q[2],q[3]))]
    r.sort(reverse=True);print(len(r),r[:8]);print(' at 60',[q for q in r if q[1]==60][:4],'\n 58-62',[q for q in r if 57<q[1]<63][:4])

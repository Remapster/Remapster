import numpy as np
from PIL import Image
from shapely.geometry import box as B_, Polygon
from shapely.ops import unary_union
a=np.array(Image.open('heightmap.street.webp'));h=a[...,0]*(45/255.)-9.03;h[a[...,3]==0]=6
def rings(level,box,open_=9,tol=1.6,minA=800,invert=False):
    x0,y0,x1,y1=box
    m=(h>level)!=invert
    bs=[]
    for y in range(y0,y1):
        r=np.concatenate([[0],m[y,x0:x1].astype(int),[0]]);d=np.diff(r)
        for s,e in zip(np.where(d==1)[0],np.where(d==-1)[0]): bs.append(B_(x0+s,y,x0+e,y+1))
    g=unary_union(bs); r=open_/2
    g=g.buffer(-r).buffer(2*r).buffer(-r)
    g=g.buffer(4).buffer(-8).buffer(4).simplify(tol)
    out=[]
    for p in getattr(g,'geoms',[g]):
        if p.area>=minA: out.append([(round(x),round(y)) for x,y in p.exterior.coords])
    return out
if __name__=='__main__':
    B={'hero':(840,290,1175,580),'west':(560,530,875,1040),'east':(1205,530,1510,1035),'se':(1120,1040,1350,1265),'south':(880,1210,1300,1560),'islets':(920,1550,1110,1720)}
    for n,b in B.items():
        for r in rings(-0.6,b,open_=25 if n!='islets' else 5,tol=2.0): print(n,len(r),r)
    for r in rings(-0.6,(690,1400,1450,1800),open_=5,tol=3,minA=5000,invert=True): print('lakeS',len(r),r)

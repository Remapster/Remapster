import numpy as np
from PIL import Image
from scipy import ndimage as N
from shapely.geometry import box
from shapely.ops import unary_union
X0,Y0,X1,Y1=750,650,1300,1290
a=np.asarray(Image.open('heightmap.caves.webp').convert('RGBA'))[Y0*2:Y1*2,X0*2:X1*2]
al=a[...,3]>127
H=-23.06+a[...,0]*61.2/255
def poly(m):
    r=[]
    for y in range(m.shape[0]):
        d=np.diff(np.r_[0,m[y].astype(int),0]);s=np.where(d==1)[0];e=np.where(d==-1)[0]
        r+= [box(X0+p/2,Y0+y/2,X0+q/2,Y0+y/2+.5) for p,q in zip(s,e)]
    return unary_union(r)
def show(name,m,tol,mn=25):
    g=poly(m); gs=getattr(g,'geoms',[g])
    for p in gs:
        if p.area<mn: continue
        print(name,'area',round(p.area))
        for i,r in enumerate([p.exterior,*p.interiors]):
            from shapely.geometry import Polygon
            if i and Polygon(r).area<mn: continue
            print('  ext' if not i else '  int',' '.join(f'{x:.0f},{y:.0f}' for x,y in r.simplify(tol).coords))
if __name__=='__main__':
    m=N.binary_closing(np.pad(al,8),iterations=3)[8:-8,8:-8]
    show('OUT',m,1.1)
    def reg(x0,y0,x1,y1):
        z=np.zeros_like(m); z[(y0-Y0)*2:(y1-Y0)*2,(x0-X0)*2:(x1-X0)*2]=1; return z
    for n,b,f in (('N',(908,843,1078,956),6),('SW',(780,1040,948,1148),-3),('E',(1036,908,1198,1084),-9)):
        r=reg(*b)&al
        mf=lambda k:N.median_filter(k.astype(np.uint8),5)>0
        show(n+' hallfloor',mf(r&(H<f+3)),.9)
        show(n+' high',mf(r&(H>f+6.3)),.9)

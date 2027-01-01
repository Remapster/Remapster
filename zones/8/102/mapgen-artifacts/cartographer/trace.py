import sys,os; sys.path[:0]=[os.getcwd(),os.getcwd()+'/scratch']
import numpy as np, measure, slope
from scipy import ndimage as nd
from shapely.geometry import Polygon
import shapely
m=slope.main.copy()
yy,xx=np.mgrid[-3:4,-3:4]; disk=xx**2+yy**2<=9.5
m=nd.binary_closing(m,disk)
lab,n=nd.label(~m)
for i in range(1,n+1):
    if (lab==i).sum()<500: m[lab==i]=True
yy,xx=np.mgrid[-3:4,-3:4]; d2=xx**2+yy**2<=6
op=nd.binary_opening(m,d2); l,_=nd.label(op); m=l==l[790-slope.V0,900-slope.U0]
g=measure.mask_polygon(m,1,(slope.U0,slope.V0))
g=max(getattr(g,'geoms',[g]),key=lambda p:p.area)
s=g.buffer(.9).buffer(-1.2).simplify(1.7)
def R(r): return [(round(x),round(y)) for x,y in r.coords]
rings=[R(s.exterior)]+[R(r) for r in s.interiors]
print(len(rings))
for r in rings: print(len(r),r)
for n,b in dict(a=(750,510,1090,880),b=(560,770,900,1070),c=(610,1000,960,1360),d=(930,800,1200,1100),e=(1060,960,1340,1230),f=(1270,1160,1490,1590)).items(): slope.pic(f'scratch/{n}.png',*b,lines=rings)

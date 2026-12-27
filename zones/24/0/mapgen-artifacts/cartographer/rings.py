import numpy as np,json,contourpy
from scipy import ndimage as nd
from shapely.geometry import Polygon,LineString
r=np.load('scratch/r40.npy'); 
def rings(m,sig=5,tol=1.1,off=(560,660)):
    f=nd.gaussian_filter(np.pad(m,8).astype(float),sig)
    c=contourpy.contour_generator(z=f).lines(.5)
    P=[Polygon((l-8+.5)/4+np.array(off)) for l in c if len(l)>8]
    return sorted([p.buffer(0) for p in P if p.area>12],key=lambda p:-p.area)
if __name__=='__main__':
    for p in rings(r):
        q=p.simplify(1.1); print(round(p.area),len(q.exterior.coords)); print(' '.join('%d,%d'%(round(x),round(y)) for x,y in q.exterior.coords))

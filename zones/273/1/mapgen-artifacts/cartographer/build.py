import json, re, pickle, numpy as np, sys
from PIL import Image
from scipy import ndimage as nd
from shapely.geometry import box, Polygon, MultiPolygon, LineString, MultiLineString, Point
from shapely.ops import unary_union, linemerge
from shapely import make_valid, set_precision, line_merge
W0=pickle.load(open('scratch/W0.pkl','rb'))
a=np.array(Image.open('heightmap.tunnels.webp'))[...,3]>0
def rect(m,x0,y0,x1,y1): m[int(y0*2):int(y1*2),int(x0*2):int(x1*2)]=False
rect(a,1203,1340,1310,1475)          # rock ring of the pit
rect(a,1185,1386,1310,1475); rect(a,1185,1340,1310,1366)
rect(a,1030,600,1050,622)            # rock past the shaft's end
rect(a,430,990,451,1050)             # fallen rock, west chamber
def disk(r): y,x=np.ogrid[-r:r+1,-r:r+1]; return x*x+y*y<=r*r
def polys(m):
    bs=[]
    for y in np.nonzero(m.any(1))[0]:
        d=np.diff(np.concatenate([[0],m[y].view(np.int8),[0]])); 
        for s,e in zip(np.nonzero(d==1)[0],np.nonzero(d==-1)[0]): bs.append(box(s/2,y/2,e/2,(y+1)/2))
    return unary_union(bs)
if __name__=='__main__' :
    m=nd.binary_closing(a,disk(3)); m=nd.binary_opening(m,disk(9))
    V=polys(m)
    b=W0.simplify(1).exterior; 
    ds=[]
    for t in np.linspace(0,1,1500):
        p=b.interpolate(t,normalized=True)
        ds.append((1 if V.contains(p) else -1)*V.boundary.distance(p))
    print('offset walk edge inside visible edge: quartiles',np.percentile(ds,[5,25,50,75,95]).round(1))
    pickle.dump(V,open('scratch/V.pkl','wb')); print(V.area,W0.area, V.geom_type)

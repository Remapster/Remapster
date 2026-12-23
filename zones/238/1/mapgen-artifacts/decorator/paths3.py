import numpy as np, json, sys
from shapely.geometry import box, shape, Polygon, MultiPolygon
from shapely.ops import unary_union
from scipy import ndimage as nd
m=np.load('scratch/pathmask.npy')
floor=shape(json.load(open('scratch/floor_all.json'))['geometry'])
import re
ds=json.load(open('scratch/water_d.json'))
def parse(d):
    pts=[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+', d)]
    return Polygon(pts)
water=unary_union([parse(d) for d in ds])
def poly(x0,y0,x1,y1):
    sub=m[y0:y1,x0:x1]
    boxes=[]
    for j in range(sub.shape[0]):
        row=sub[j]; i=0
        idx=np.flatnonzero(np.diff(np.r_[0,row.astype(int),0]))
        for s,e in zip(idx[::2],idx[1::2]):
            boxes.append(box(x0+s,y0+j,x0+e,y0+j+1))
    return unary_union(boxes)
regions=[(1150,880,1728,1470)]
out=[]
for r in regions:
    p=poly(*r)
    p=p.buffer(4).buffer(-6).buffer(2)   # smooth, drop thin bits
    con=[box(1458,1370,1494,1437), Polygon([(1450,1298),(1425,1318),(1372,1322),(1372,1358),(1392,1376),(1392,1405),(1458,1405),(1458,1437),(1494,1437),(1494,1405),(1555,1405),(1558,1378),(1575,1365),(1575,1342),(1558,1315),(1528,1308),(1505,1296)])]
    p=unary_union([p]+con).buffer(3).buffer(-3)
    p=p.intersection(floor.buffer(-3)).difference(water.buffer(6)).intersection(box(0,0,2048,1434))
    for g in (p.geoms if hasattr(p,'geoms') else [p]):
        if g.geom_type!='Polygon' or g.area<1500: continue
        g=g.simplify(2.5)
        out.append(g); print(round(g.area),[round(v) for v in g.bounds],len(g.exterior.coords),len(g.interiors))
def ring(r):
    c=list(r.coords)[:-1]; return 'M'+' L'.join(f'{x:.0f},{y:.0f}' for x,y in c)+' Z'
json.dump([' '.join([ring(g.exterior)]+[ring(i) for i in g.interiors if Polygon(i).area>400]) for g in out],open('scratch/paths_d.json','w'))

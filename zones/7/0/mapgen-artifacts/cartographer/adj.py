import sys;sys.path[:0]=['.','scratch']
from newmask import *
from shapely import union_all
T=shapes('scratch/prev.svg','floor-(3|4)');P=shapes('scratch/prev.svg','floor-2')
pl=union_all([p for _,p in P])
for i,p in T:
    q=p.buffer(.06).intersection(pl);
    for z in getattr(q,'geoms',[q]):
        if z.length>.3:print(i,'touches plain',[round(v,1) for v in z.bounds])
for i,p in P:
    for r in p.interiors:
        z=Polygon(r)
        if z.area>3000:print(i,'hole',round(z.area),[round(v,1) for v in z.bounds],len(r.coords))
for i,p in shapes('scratch/prev.svg','wall-'):
    if p.intersects(box(1240,1014,1388,1188)):print(i,round(p.area,1),[round(v) for v in p.bounds],end='; ')

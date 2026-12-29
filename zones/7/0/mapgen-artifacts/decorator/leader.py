import sys; sys.path.insert(0,'scratch')
from tor import *
from shapely.geometry import LineString, Point
import math
s=open('drawing.svg').read(); W=[]
for t in re.findall(r'<path [^>]*data-layer="walls"[^>]*>',s):
    for sub in re.split(r'(?=M)',re.search(r' d="([^"]*)"',t)[1]):
        p=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        if len(p)>1: W.append((re.search(r'id="([^"]*)"',t)[1],LineString(p+([p[0]] if 'Z' in sub else []))))
al=unary_union([l for _,l in W]); F=unary_union([g for _,g in all_floor()])
al=al.intersection(box(400,900,1600,1250)); AB=al.buffer(5)
import shapely; shapely.prepare(al); shapely.prepare(AB)
def score(pts):
    L=LineString(pts); n=0
    x=al.intersection(L); n=len(getattr(x,'geoms',[x])) if not x.is_empty else 0
    near=L.intersection(AB).length
    return n,round(near)
def best(dots,ends,side):
    R=[]
    for d in dots:
        for e in ends:
            for bx in range(*side):
                for f in (0,1):   # diagonal first, or flat first
                    dy=e[1]-d[1]; 
                    if f==0: pts=[d,(bx,e[1]),e]
                    else: pts=[d,(bx,d[1]),e] 
                    a=score(pts); R.append((a[0]*12+a[1],a,pts))
    R.sort(key=lambda r:r[0]); return R[:6]
end=(1571,926)
print('now',score([(1353,1083),(1404,1083),(1561,926),end]))
for r in best([(x,y) for x in range(1336,1354,4) for y in range(1048,1100,4)],[end],(1400,1560,6)): print(r)
cl=[(round(al.distance(Point(x,y)),1),x,y,F.contains(Point(x,y))) for x in range(635,690,2) for y in range(1060,1115,2)]
cl.sort(reverse=True); print(cl[:10],[c for c in cl if not c[3]][:8])
e2=(413,1176)
print('now',score([(655,1086),(565,1176),e2]))
for r in best([(c[1],c[2]) for c in cl if c[0]>5.5][:60],[e2],(430,640,6)): print(r)

import sys;sys.path.insert(0,'scratch')
from base import FL
from shapely.geometry import box,Point
s=FL[0][1].intersection(box(800,1300,1000,1470))
for r in (.2,.6,1,1.5,2,2.5):
    e=s.buffer(-r);g=list(getattr(e,'geoms',[e]))
    print(r,[next((i for i,a in enumerate(g) if a.distance(Point(p))<1),None) for p in ((835,1385),(900,1430))])

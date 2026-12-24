import sys;sys.path.insert(0,'scratch')
from trees import *
from shapely.geometry import box
from shapely.ops import unary_union
from shapely.prepared import prep
T0=[(1251,710),(1282,738),(1198,726),(1226,770),(1154,774),(1122,758),(1082,810),(1022,789),(1046,825),(994,869),(966,848),(895,878),(861,931),(895,970),(858,1014),(890,1078),(858,1098),(922,1126),(956,1166),(989,1204),(959,1225),(986,1269),(1026,1276),(926,1305),(870,1347),(959,1352),(926,1381),(961,1423),(1061,1464),(1005,1497),(1065,1530),(1117,1563),(1094,1591),(1142,1599),(1122,1647)]
import random
rb=prep(road.buffer(1.5));wb=prep(unary_union([l for _,l in W]).buffer(3))
todo=[i for i in T if road.distance(B[i])<1 or i in (8,22,27,12)]
free={}
for i in todo:
    gx,gy=T0[i-1];c=[]
    for dx in range(-60,61):
        for dy in range(-60,61):
            if (dx+dy)%2 and i not in (5,6,11,14,24): continue
            for k in (.9,.95):
                x,y=gx+dx,gy+dy+27*k;b=body(x,y,k)
                if rb.intersects(b) or wb.intersects(b): continue
                l=LineString([(gx,gy),(x,y-27*k)])
                if l.intersection(road).length>5 or any(w.intersects(l) for _,w in W): continue
                c.append((round((dx*dx+dy*dy)**.5),x,round(y,1),k))
    free[i]=sorted(c)
base={i:T[i] for i in T if i not in todo}
best=None;random.seed(1)
for _ in range(400):
    o=todo[:];random.shuffle(o);d=dict(base);cost=0
    for i in o:
        r=next((c for c in free[i] if not any(abs(c[1]-t[0])<29 and abs(c[2]-t[1])<(54 if abs(c[1]-t[0])<14 else 34) for t in d.values())),None)
        if r: d[i]=r[1:];cost+=r[0]
        else: cost+=200
    if best is None or cost<best[0]: best=(cost,d)
for i in todo: print(i,'game centre',T0[i-1],'was',tuple(round(v,1) for v in T[i]),'->',best[1].get(i),len(free[i]))
json.dump({i:best[1].get(i) for i in todo},open('scratch/fit.json','w'))

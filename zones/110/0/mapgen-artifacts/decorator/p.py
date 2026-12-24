import re
s=open('scratch/trees.py').read()
a=s.index("    return Polygon([(x-1.5,y)");b=s.index("\nT={}")
s=s[:a]+'''    q=[(14.6,54.4),(15,43.9),(9,43.6),(1.6,41),(7.2,30.8),(4.6,31),(10.4,20.8),(8,21),(13.4,11.8),(11.5,12),(16,2),(20.5,12),(18.6,11.8),(24,21),(21.6,20.8),(27.4,31),(24.8,30.8),(30.4,41),(23,43.6),(17,43.9),(17.4,54.4)]
    return Polygon([(x+(u-16)*k,y+(v-54)*k) for u,v in q])'''+s[b:]
open('scratch/trees.py','w').write(s)
f=open('scratch/fit.py').read()
f=f[:f.index("rb=prep")]+'''import random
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
'''
open('scratch/fit.py','w').write(f)

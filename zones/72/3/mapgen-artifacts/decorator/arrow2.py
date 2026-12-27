import sys;sys.path.insert(0,'scratch')
from arrow import *
res=[]
for (cx,cy,ct) in ((1011,1111,117),(1037,1112,75),(1045,1105,57),(990,1108,120),(1058,1108,60)):
  for th in range(ct-10,ct+11):
    g1,h1,t1=(A.rotate(q,th,origin=(0,0)) for q in(g0,h0,t0))
    for i in range(-12,13):
      for j in range(-16,17):
        X,Y=cx+i*.5,cy+j*.5
        h=A.translate(h1,X,Y)
        if not court.contains(h) or not hall.contains(A.translate(t1,X,Y)): continue
        g=A.translate(g1,X,Y); d=g.distance(O); e=h.distance(led)-1.5
        if d<.7 or e<1: continue
        # distance of anchor along the arrow to the ledge line it crosses
        res.append((round(d,2),round(e,1),X,Y,th,round(Point(X,Y).distance(led),1)))
res.sort(reverse=True); seen=[]
print(len(res))
for q in res:
    if all(abs(q[2]-s[2])>3 or abs(q[4]-s[4])>4 for s in seen): seen.append(q);print(q)
    if len(seen)>11:break

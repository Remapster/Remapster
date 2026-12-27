import sys;sys.path.insert(0,'scratch')
import water as w
from collections import deque
from shapely.prepared import prep
c=[c for c in w.cs if c.contains(w.Point(1200,480))][0]; p=prep(c)
memo={}
ok=lambda q:memo.setdefault(q,p.contains(w.Point(q)))
s=(1200,480);prev={s:None};d=deque([s]);end=None
while d:
    q=d.popleft()
    if q[1]>1450 or q[0]<600 and q[1]>800: end=q;break
    if q[1]<440: continue
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        r=(q[0]+dx,q[1]+dy)
        if r not in prev and 60<r[0]<1990 and ok(r): prev[r]=q;d.append(r)
print(end);L=[]
while end: L.append(end);end=prev[end]
print(L[::15])

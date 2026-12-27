import sys; sys.path.insert(0,'.')
import numpy as np, measure as m
from collections import deque
r=m.heights('drifts',1264,890,1392,960); print(type(r), [getattr(x,'shape',x) for x in r])
f,k,o=r[0],r[1],r[2] if len(r)>2 else None
f=np.asarray(f,float); H,W=f.shape
for climb in (0.5,):
  for name,src,dst in(('N->S',1,-1),('S->N',-1,1)):
    # start row: 895 (north) or 955 (south), at x 1330
    rn=int((895-890)*k); rs=int((955-890)*k); sr=rn if src==1 else rs; er=rs if src==1 else rn
    c=int((1330-1264)*k); seen=np.zeros((H,W),bool); par={}; q=deque([(sr,c)]); seen[sr,c]=1; end=None
    while q:
      y,x=q.popleft()
      if y==er: end=(y,x);break
      for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        Y,X=y+a,x+b
        if 0<=Y<H and 0<=X<W and not seen[Y,X] and np.isfinite(f[Y,X]) and abs(f[Y,X]-f[y,x])<=climb:
          seen[Y,X]=1; par[Y,X]=(y,x); q.append((Y,X))
    print(climb,name,'reached' if end else 'blocked')
    if end and name=='N->S':
      p=[end]
      while p[-1] in par:p.append(par[p[-1]])
      print([(round(1264+x/k,1),round(890+y/k,1),round(float(f[y,x]),1)) for y,x in p[::-1][::8]])

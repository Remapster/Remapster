import sys; sys.path.insert(0,'.')
import numpy as np, measure as m
from scipy import ndimage as nd
from collections import deque
f,k,o=m.heights('drifts',1264,890,1392,960)
g=np.where(np.isfinite(f),f,1e3); s=~np.isfinite(f)
for ax in(0,1):
  d=np.abs(np.diff(g,axis=ax))>1
  if ax: s[:,1:]|=d; s[:,:-1]|=d
  else: s[1:]|=d; s[:-1]|=d
D=nd.distance_transform_edt(~s)[path]; ok=D>.5
st=(int(8*k),int(66*k)); q=deque([st]); par={st:None}
while q:
  p=q.popleft()
  if p[0]==int(65*k): break
  for a,b in((1,0),(0,1),(0,-1),(-1,0)):
    n=(p[0]+a,p[1]+b)
    if 0<=n[0]<ok.shape[0] and 0<=n[1]<ok.shape[1] and ok[n] and n not in par: par[n]=p;q.append(n)
L=[]
while p: L.append(p);p=par[p]
L=L[::-1]
print([(1264+x/k,890+y/k,round(float(f[y,x]),1),round(float(D[y,x]),1)) for y,x in L[::6]])

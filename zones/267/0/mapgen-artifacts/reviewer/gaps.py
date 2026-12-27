import sys; sys.path.insert(0,'.')
import numpy as np, measure as m
from scipy import ndimage as nd
f,k,o=m.heights('drifts',1264,890,1392,960)
g=np.where(np.isfinite(f),f,1e3)
s=np.zeros(f.shape,bool)
d=np.abs(np.diff(g,axis=1))>1; s[:,1:]|=d; s[:,:-1]|=d
d=np.abs(np.diff(g,axis=0))>1; s[1:]|=d; s[:-1]|=d
s|=~np.isfinite(f); dist=nd.distance_transform_edt(~s)[path]
for r in (0.3,0.5,0.75,1,1.25,1.5,2,2.5,3):
  l,n=nd.label(dist>r)
  a=set(l[int(8*k)][l[int(8*k)]>0]); b=set(l[int(65*k)][l[int(65*k)]>0]); c=a&b
  if not c: print(r,'blocked');continue
  a0=int(8*k)
  M=np.isin(l,list(c)); out=[]
  for y in (906,910,914,918):
    row=M[int((y-890)*k)]; ll,nn=nd.label(row); out.append((y,[(1264+np.where(ll==i)[0].min()/k,1264+np.where(ll==i)[0].max()/k) for i in range(1,nn+1)]))
  print(r,'yalm radius joined',[(y,[(float(p),float(q)) for p,q in v]) for y,v in out])

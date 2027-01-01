import re,math,subprocess,collections
from PIL import Image
import numpy as np
exec(open('scratch/bar.py').read().split("print(d[0]")[0])
a=np.array(Image.open('heightmap.L0.webp'))[:,:,3]==0
H,W=a.shape
# thin strips: void that is gone after opening with 7 px
def box(m,r,f):
  out=m.copy()
  for ax in(0,1):
    o=out.copy()
    for k in range(-r,r+1): o=f(o,np.roll(out,k,ax))
    out=o
  return out
er=box(a,5,np.logical_and); big=box(er,7,np.logical_or)
thin=a&~big
ys,xs=np.nonzero(thin); S=set(zip(xs.tolist(),ys.tolist())); comps=[]
while S:
  s=S.pop(); q=[s]; c=[s]
  while q:
    x,y=q.pop()
    for dx in range(-2,3):
      for dy in range(-2,3):
        n=(x+dx,y+dy)
        if n in S: S.remove(n); q.append(n); c.append(n)
  comps.append(c)
res=[]
for c in comps:
  p=np.array(c)/4
  ext=math.hypot(*(p.max(0)-p.min(0)))
  if ext<9: continue
  dd=[near(tuple(q))[0] for q in p[::max(1,len(p)//12)]]
  if sorted(dd)[len(dd)//3]<6: continue
  m=p.mean(0); u,s,v=np.linalg.svd(p-m); t=v[0]; n=v[1]
  pr=(p-m)@t; order=np.argsort(pr); ends=[p[order[0]],p[order[-1]]]
  mid=p[np.argmin(abs(pr))]
  r=subprocess.run(['./mgpy','measure.py','line',*[str(round(float(z),1)) for z in (*(mid-3*n),*(mid+3*n))]],capture_output=True,text=True).stdout
  fl=[[float(z) for z in re.findall(r'(-?[\d.]+) (?:to (-?[\d.]+) )?yalm$',l)[0] if z] for l in r.splitlines() if 'floor (' in l]
  hs=[z for f in fl for z in f]
  jump=0
  seg=r.splitlines()
  for i,l in enumerate(fl[:-1]): jump=max(jump,max(min(abs(x-y) for x in l for y in fl[i+1]),0))
  cell=chr(65+int((mid[0]-64)//128))+'-'+str(int((mid[1]-64)//128)+1)
  res.append((round(ext),cell,[round(float(z)) for z in (*ends[0],*mid,*ends[1])],round(jump,1),round(min(dd))))
res.sort(key=lambda r:-r[0])
print(len(res))
for r in res: print(*r)

import json
import numpy as np
from PIL import Image
T={1:'cave',2:'cave',3:'tunnels',4:'cave',5:'caves',6:'tunnel',7:'tunnels'}
th=np.linspace(0,2*np.pi,32,endpoint=False)
for m in T:
  d=json.load(open(f'maps/{m}/heightmap.{T[m]}.json'))['height'];a=np.asarray(Image.open(f'maps/{m}/heightmap.{T[m]}.webp')).astype(float)
  h=np.where(a[...,3]>0,d['min']+a[...,0]/255*(d['max']-d['min']),np.nan)[1200:2900,900:3100]
  def at(r):return np.stack([np.roll(np.roll(h,-int(round(r*np.sin(t))),0),-int(round(r*np.cos(t))),1) for t in th])
  best=np.zeros(h.shape);rad=np.zeros(h.shape)
  O={r:at(r) for r in range(3,15)}
  for r in range(5,12):
    ring=np.maximum(np.maximum(O[r-1],O[r]),O[r+1])
    out=O[r+3] if r+3 in O else O[14]
    inn=O[r-2]
    s=np.nanmean((ring-out>.4)&(ring-inn>.4),0) if True else 0
    u=s>best;best[u]=s[u];rad[u]=r
  found=[]
  b=best.copy()
  while True:
    i=np.unravel_index(np.argmax(b),b.shape)
    if b[i]<.72:break
    found.append(((i[1]+900)//2,(i[0]+1200)//2,'d%d'%rad[i],round(float(b[i]),2)));b[max(0,i[0]-16):i[0]+17,max(0,i[1]-16):i[1]+17]=0
  print(m,len(found),[tuple(int(q) if not isinstance(q,(str,float)) else q for q in f) for f in found])

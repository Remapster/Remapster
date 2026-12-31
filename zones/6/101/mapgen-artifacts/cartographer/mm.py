# minimax slope route: smallest worst slope (3 px baseline) from the ice to each shelf
import numpy as np,heapq
from PIL import Image
from scipy import ndimage as nd
a=np.array(Image.open('heightmap.arena.webp')).astype(float);h=a[...,0]*44.7/255-16.65;ok=a[...,3]>0
hs=nd.gaussian_filter(h,1.5);gy,gx=np.gradient(hs);s=np.degrees(np.arctan(np.hypot(gx,gy)*9.6));s[~ok]=99
S=(1000,720)
D=np.full(h.shape,999.);prev={};D[S[1],S[0]]=0;q=[(0,S[1],S[0])]
while q:
  d,y,x=heapq.heappop(q)
  if d>D[y,x]:continue
  for dy,dx in((0,1),(1,0),(0,-1),(-1,0)):
    v,u=y+dy,x+dx
    if 350<v<1700 and 500<u<1550:
      n=max(d,s[v,u])
      if n<D[v,u]: D[v,u]=n;prev[v,u]=(y,x);heapq.heappush(q,(n,v,u))
for nme,t in {'G6':(850,700),'J6':(1230,740),'F8':(820,1100),'J9':(1180,1110),'strip':(915,1200),'way':(1100,1400),'Wtrench':(625,700),'Ealc':(1335,700),'E9':(1420,1130),'I10':(1150,1280),'F7':(700,910),'K7':(1345,890)}.items():
  p=(t[1],t[0]);w=D[p];pts=[]
  while p in prev:
    if s[p]>w-3: pts.append((p[1],p[0]))
    p=prev[p]
  print(nme,round(w,1),pts[:1],pts[len(pts)//2:len(pts)//2+1],pts[-1:],len(pts))

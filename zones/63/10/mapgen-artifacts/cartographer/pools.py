import sys;sys.path.insert(0,"scratch")
import numpy as np
from PIL import Image
from scipy import ndimage as N
from shapely.geometry import Polygon,box
from shapely.ops import unary_union
import re
src=open("scratch/build.py").read()
g={};exec(src[:src.index("P=lambda")],g)
R=lambda s:[tuple(map(int,p.split(","))) for p in s.split()]
floor=Polygon(R(g["ne"]+" "+g["sw"]+" "+g["w"]),[R(v) for v in g["isl"].values()])
wall=floor.boundary
a=np.asarray(Image.open("views/texture.cave-770-770-1270-1280-x4.png").convert("RGB")).astype(int)
m=(a[...,0]>220)&(a[...,1]>100)&(a[...,1]<180)&(a[...,2]<90)
l,n=N.label(m)
for i,s in enumerate(N.find_objects(l),1):
  q=l[s]==i
  if q.sum()<300 or q.sum()>60000: continue
  y0,x0=s[0].start,s[1].start
  bs=[]
  for y in range(q.shape[0]):
    d=np.diff(np.r_[0,q[y].astype(int),0])
    for b,e in zip(np.where(d==1)[0],np.where(d==-1)[0]): bs.append(box(770+(x0+b)/4,770+(y0+y)/4,770+(x0+e)/4,770+(y0+y+1)/4))
  p=unary_union(bs)
  if p.geom_type!="Polygon": p=max(p.geoms,key=lambda z:z.area)
  if p.intersection(floor).area<.5*p.area: continue
  p=p.simplify(.7)
  print(i,"area",round(p.area),"wall gap",round(p.distance(wall),1),"out",round(p.difference(floor).area,1))
  for r in [p.exterior,*p.interiors]: print("   "," ".join("%d,%d"%(round(x),round(y)) for x,y in list(r.coords)[:-1]))

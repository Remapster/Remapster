import re
from shapely.geometry import *
s=open('out/drawing.svg').read(); d=re.search(r'id="floor-1"[^>]* d="([^"]+)"',s)[1]
r=[[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',x)] for x in d.split('Z') if x.strip()]
F=Polygon(r[0],r[1:])
g=F.buffer(-4.8).buffer(4.9); 
for h in getattr(F.difference(g),'geoms',[]):
  # a pinch touches two or more separate parts of the wall
  t=h.buffer(.3).intersection(F.boundary); n=len(getattr(__import__('shapely').line_merge(t),'geoms',[1]))
  if n>1: print([round(c) for c in h.bounds],round(h.area,1),n)

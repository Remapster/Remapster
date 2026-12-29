import sys; sys.path.insert(0,'scratch'); sys.argv=['x','E','0.92']
import re
from tor import *; from gaps import ink,poly
from shapely.geometry import LineString, Point
from shapely import prepare
s=open('out/decor.svg').read()
B=box(1300,890,1600,1110)
I=ink().intersection(B); gas=unary_union([poly(m) for m in re.findall(r'<path id="gas-\d+-edge"[^>]* d="([^"]*)"',s)])
cl=unary_union([poly(m) for m in re.findall(r'<path id="cliff-(?:\d+|faces)"[^>]* d="([^"]*)"',s)])
near=I.buffer(4)
for g in (I,gas,cl,near): prepare(g)
R=[]
for x in range(1322,1358,3):
  for y in range(1044,1070,3):
    dc=cl.distance(Point(x,y))
    if dc<5: continue
    for ex in range(1376,1530,4):
      for ey in (926,):
        l=LineString([(x,y),(ex,ey)])
        g=gas.distance(l)
        if g<3: continue
        hit=l.intersection(I); n=len(getattr(hit,'geoms',[hit])) if not hit.is_empty else 0
        R.append((round(l.intersection(near).length+3*n+l.intersection(cl).length-min(dc,9),1),n,round(l.intersection(near).length),round(l.intersection(cl).length),round(dc,1),round(g,1),(x,y),(ex,ey)))
R.sort(); print(*R[:25],sep='\n')

import re
from shapely.geometry import *
from shapely.ops import unary_union
s=open('out/drawing.svg').read(); W=[];Fl=[]
for m in re.finditer(r'<path ([^>]*?) d="([^"]+)"',s):
  a,d=m[1],m[2]; i=re.search(r'id="([^"]+)',a)[1]
  subs=[([tuple(map(float,p.split(','))) for p in re.findall(r'\d+,\d+',x)],'Z' in x) for x in re.findall(r'M[^M]+',d)]
  if 'rm-f-' in a: Fl.append((i,Polygon(subs[0][0],[r for r,_ in subs[1:]])))
  else:
    for p,z in subs: W.append((i,LineString(p+[p[0]] if z else p)))
f=unary_union([p.buffer(.4) for _,p in Fl]).difference(unary_union([l for _,l in W]).buffer(.4))
for g in getattr(f,'geoms',[f]):
  if g.area>5: print(round(g.area),[round(c) for c in g.bounds], [q for q in [(1150,1234),(1187,1215),(1120,1235),(960,1207)] if g.contains(Point(q))])

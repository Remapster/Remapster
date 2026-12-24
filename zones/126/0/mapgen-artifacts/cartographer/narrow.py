import re
from shapely.geometry import LineString,Point
s=open('out/drawing.svg').read();W={}
for m in re.finditer(r'<path id="([\w-]+)" class="rm-s-wall" data-layer="walls"[^>]* d="([^"]+)"',s):
    c=[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',m[2])]
    W[m[1]]=LineString(c+([c[0]] if 'Z' in m[2] else []))
for i,a in W.items():
  for j,b in W.items():
    if i<j and a.distance(b)>0.1 and a.distance(b)<9: print('gap',i,j,round(a.distance(b),1),[tuple(map(round,g.interpolate(g.project(Point(b.interpolate(b.project(a.centroid)))) if 0 else 0).coords[0])) for g in [a]][:0], min(((round(a.interpolate(t).distance(b),1),round(a.interpolate(t).x),round(a.interpolate(t).y)) for t in range(int(a.length)))))
ends={}
for i,a in W.items():
    if a.coords[0]!=a.coords[-1]:
        for e in(a.coords[0],a.coords[-1]): ends.setdefault(e,[]).append(i)
for e,v in ends.items():
    n=[i for i in W if W[i].distance(Point(e))<.1]
    if len(v)==2 and len(n)==2: print('joint of two',e,v)

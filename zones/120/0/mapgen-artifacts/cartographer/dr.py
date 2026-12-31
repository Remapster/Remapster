import re
from shapely.geometry import Polygon,LineString,Point
s=open('out/drawing.svg').read()
g=s[s.index('<g id="towers"'):s.index('<g id="side-cave"')]
A=[]
for m in re.finditer(r'<path id="[^"]+"[^>]* d="([^"]+)"',g):
    q=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',m[1])]
    A.append(LineString(q).convex_hull.buffer(7))
for l in open('scratch/drops.txt'):
    m=re.search(r'([\d.]+) yalm down.*?([\d.]+) long +\((\d+), (\d+)\)',l)
    if m and float(m[1])>=2 and not any(a.contains(Point(int(m[3]),int(m[4]))) for a in A): print(l.strip())

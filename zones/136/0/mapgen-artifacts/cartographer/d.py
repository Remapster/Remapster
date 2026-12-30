import re
from shapely.geometry import LineString,Point
s=open('out/drawing.svg').read()
P=lambda d:[tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',d)]
for m in re.finditer(r'<path id="(wall-[^"]+)"[^>]* d="([^"]+)"',s):
    l=LineString(P(m[2])); 
    if l.distance(Point(979,1231))<25: print(m[1],[ (c,round(l.distance(Point(c)),2)) for c in [(977,1230),(979,1231),(980,1232),(979,1232),(980,1231)]],[p for p in l.coords if abs(p[0]-979)<30 and abs(p[1]-1231)<30])
f=re.search(r'id="floor-1".* d="([^"]+)"',s)[1]
for q in f.split('M')[1:]:
    a=P(q)
    if len(a)<14: print(a)

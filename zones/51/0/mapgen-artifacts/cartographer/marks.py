import re,sys
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
s=open('out/drawing.svg').read(); P=[]
for t in re.findall(r'<path [^>]*rm-f-[^>]*>',s):
    d=re.search(r' d="([^"]+)"',t)[1]; r=[[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',x)] for x in d.split('M')[1:]]
    P.append(Polygon(r[0],r[1:]).buffer(0))
U=unary_union(P)
b=open('brief.md').read(); b=b[b.index('## Markers'):b.index('## The pictures')]
for n,x,y in re.findall(r'\| (\w+) \| \((\d+), (\d+)\)',b):
    d=U.distance(Point(int(x),int(y)))
    if d>0: print(n,x,y,'off by',round(d,1))

import re,sys
from shapely.geometry import Polygon,Point
from shapely.ops import unary_union
s=open('out/drawing.svg').read()
F=[]
for m in re.finditer(r'<path [^>]*data-layer="(floor-L0|context)"[^>]*>',s):
    i=re.search(r'id="([^"]+)"',m[0])[1]; d=re.search(r' d="([^"]+)"',m[0])[1]
    g=None
    for sub in d.split('M')[1:]:
        p=Polygon([tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]).buffer(0)
        g=p if g is None else g.symmetric_difference(p)
    F.append((i,g))
t=open('brief.md').read().split('## Hollows with water')[1].split('## Warnings')[0]
for m in re.finditer(r'\| (\S+) \| \((\d+), (\d+)\) \| (\d+) \| ([\d.]+)',t):
    p=Point(int(m[2]),int(m[3])); hit=[(i,round(g.boundary.distance(p),1)) for i,g in F if g.contains(p)]
    print(m[1],m[2],m[3],'yalm2',m[4],'deep',m[5],hit or 'no floor')

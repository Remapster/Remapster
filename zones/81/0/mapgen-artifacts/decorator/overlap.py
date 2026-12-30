import re
from shapely.geometry import Polygon,LineString,box
from shapely.ops import unary_union
D=open('out/decor.svg').read(); W=open('drawing.svg').read()
P=lambda d:[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
roads={m[0]:Polygon(P(m[1])).buffer(0) for m in re.findall(r'id="(road-\d+)"[^>]* d="([^"]+)"',D)}
water=unary_union([Polygon(P(m)).buffer(0) for m in re.findall(r'id="water-[^>]* d="([^"]+)"',D)])
walls={m[0]:LineString(P(m[1])) for m in re.findall(r'id="(wall-\d+)"[^>]* d="([^"]+)"',W) if len(P(m[1]))>1}
for i,x,y,w,h in re.findall(r'id="(tree-\d+)"[^>]* x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"',D):
    x,y,w,h=map(float,(x,y,w,h)); b=box(x,y,x+w,y+h)
    r=[(k,round(b.intersection(v).area),[round(t) for t in b.intersection(v).bounds]) for k,v in roads.items() if b.intersects(v)]
    l=[k for k,v in walls.items() if b.intersects(v)]
    if r or l or b.intersects(water): print(i,r,l,'water' if b.intersects(water) else '')

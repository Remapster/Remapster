# floor of the drawing narrower than 6 px between walls, on walkable ground
import re,json
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
s=open('out/drawing.svg').read();L=[]
P=lambda t:[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',t)]
for m in re.finditer(r'<path id="([^"]+)" [^>]*data-layer="walls"[^>]* d="([^"]+)"',s):
    p=P(m[2]); p+= [p[0]] if m[2].endswith('Z') else []
    L.append((m[1],LineString(p)))
fl=re.search(r'id="floor-1"[^>]* d="([^"]+)"',s)[1]
r=[Polygon(P(x)) for x in fl.split('Z') if x.strip()]
F=r[0].buffer(0).difference(unary_union([x.buffer(0) for x in r[1:]]))
free=F.difference(unary_union([l for _,l in L]).buffer(1.5))
o=free.buffer(-1.6).buffer(1.7)
for g in getattr(free.difference(o),'geoms',[]):
    if g.area<4: continue
    near=[i for i,l in L if l.distance(g)<1.7]
    n=len(getattr(free.difference(g.buffer(.2)),'geoms',[0]))-len(getattr(free,'geoms',[0]))
    print([round(v) for v in g.bounds],'area',round(g.area,1),near,'splits' if n>0 else '')

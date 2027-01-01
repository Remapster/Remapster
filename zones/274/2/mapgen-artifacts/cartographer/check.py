import re
from shapely.geometry import Polygon,LineString
from shapely.ops import unary_union
s=open('out/drawing.svg').read();F={}
for i,d in re.findall(r'<path id="(floor-\d+)"[^>]* d="([^"]+)"',s):
    R=[Polygon([tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',q)]) for q in d.split('Z') if q.strip()]
    assert all(r.is_valid for r in R),i
    g=R[0]
    for r in R[1:]: g=g.symmetric_difference(r)
    F[i]=g
U=unary_union(list(F.values()));print(U.geom_type,[ (round(a.area)) for a in getattr(U,'geoms',[U])])
for i,d in re.findall(r'<path id="(wall-[\w.]+)"[^>]* d="([^"]+)"',s):
    P=[tuple(map(int,p.split(','))) for p in re.findall(r'\d+,\d+',d)]
    l=LineString(P)
    if l.difference(unary_union([f.boundary for f in F.values()]).buffer(.01)).length>1: print('off floor edge',i)
    for a,b in zip(P,P[1:]):
        x,y=abs(a[0]-b[0]),abs(a[1]-b[1])
        if x and y and x!=y and i not in '': 
            n=int(i.startswith('wall')); 
            g=[k for k in re.findall(r'<g id="([^"]+)"',s[:s.index('"%s"'%i)])][-1]
            if 'hall' not in g or 'diamond' in g: print('slanted',g,i,a,b)

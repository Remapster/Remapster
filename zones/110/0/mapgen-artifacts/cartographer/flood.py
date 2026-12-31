import re
from shapely.geometry import LineString,Polygon,Point
from shapely.ops import unary_union
s=open('out/drawing.svg').read()
P=lambda d:[[tuple(map(float,p.split(','))) for p in re.findall(r'-?[\d.]+,-?[\d.]+',q)] for q in d.split('M')[1:]]
el=[dict(re.findall(r'([\w-]+)="([^"]*)"',m)) for m in re.findall(r'<path ([^>]*)/>',s)]
f1=P([e for e in el if e['id']=='floor-1'][0]['d'])
fl=Polygon(f1[0],f1[1:]).buffer(0)
w=[LineString(q) for e in el if e['data-layer']=='walls' for q in P(e['d'])]
for r in(.5,1.5,4,7):
    d=fl.difference(unary_union([l.buffer(r) for l in w]))
    print(r,[(round(g.area),[round(v) for v in g.bounds]) for g in getattr(d,'geoms',[d]) if g.area>60])

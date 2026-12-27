import sys; sys.path.insert(0,'scratch')
from base import *
W=walk()
F=W.buffer(3).buffer(-5).buffer(2)
print(F.geom_type,F.area,[ (round(g.area),[round(x) for x in g.bounds]) for g in getattr(F,'geoms',[F])])
G=max(getattr(F,'geoms',[F]),key=lambda g:g.area)
for i in G.interiors:
    p=Polygon(i)
    if p.area>20: print('hole',round(p.area),[round(x) for x in p.bounds])
E=G.boundary.buffer(9)
for k,(at,subs) in traced().items():
    if at['data-trace']!='field' : continue
    L=MultiLineString([s for s in subs if len(s)>1])
    r=L.intersection(G).difference(E)
    if r.length>8: print(k,at.get('data-h'),at.get('data-kind'),round(L.length),'in',round(r.length),[round(x) for x in r.bounds],at['d'] if r.length>20 else '')

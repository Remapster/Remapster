import sys; sys.path.insert(0,'scratch')
from build import main
r=4.8
o=main.buffer(-r).buffer(r+.05); parts=list(getattr(o,'geoms',[o])); print(len(parts))
d=main.difference(o); 
for g in getattr(d,'geoms',[d]):
    t=[i for i,p in enumerate(parts) if p.distance(g)<.2]
    if len(t)>1: print([round(x) for x in g.bounds],round(g.area),t)
for i,p in enumerate(parts): print(i,[round(x) for x in p.bounds],round(p.area))

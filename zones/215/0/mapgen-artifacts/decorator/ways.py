import sys; sys.path.insert(0,'scratch')
from geo import *
from r3 import composed
from shapely.prepared import prep
D=paths('drawing.svg'); C=paths('out/decor.svg')
O=composed(); walls=unary_union([make_valid(g) for g in O.values()]).buffer(0)
def recipe(fl,r):
    area=fl.buffer(3); w=walls.intersection(area)
    edge=fl.boundary.difference(walls)          # where the floor's edge runs in the open: mouths, the Tor
    cut=[l for l in getattr(edge,'geoms',[edge]) if max(walls.distance(l.interpolate(t,normalized=True)) for t in [i/20 for i in range(21)])>1]
    w=w.union(unary_union(cut).buffer(.03))
    parts=getattr(area.difference(w),'geoms',[area.difference(w)])
    keep=[]
    for p in parts:
        a=p.intersection(fl).area
        if p.area>.5 and a/p.area>.5: keep.append(p.intersection(fl.union(walls.buffer(1.2))).buffer(.04))
    k=unary_union(keep)
    return k.union(k.buffer(r).intersection(walls))
if __name__=='__main__':
    fl=poly(D['floor-100'][1]); W=poly(C['ways-west'][1])
    for r in (.3,.5,.75,1,1.25):
        g=recipe(fl,r); print(r,'symdiff',round(g.symmetric_difference(W).area,1),'missing',round(W.difference(g).area,1))

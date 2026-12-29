import sys; sys.path.insert(0,'scratch')
from geo import *
from shapely.affinity import scale
import numpy as np
D=paths('drawing.svg'); C=paths('out/decor.svg')
M=open('preview/map.svg').read()
def composed():
    o={}
    for m in re.finditer(r'<path id="((?:wall|ledge)-[^"]*)"([^>]*)>',M):
        d=re.search(r' d="([^"]*)"',m[2])
        if d and 'rm-f-ink' in m[2]: o[m[1]]=scale(poly(d[1]),4,4,origin=(0,0))
    return o
if __name__=='__main__':
    O=composed(); w=unary_union([make_valid(g) for g in O.values()])
    print(len(O),'composed walls',w.bounds)
    fl=poly(D['floor-100'][1]); W=poly(C['ways-west'][1])
    for r in (-.6,-.5,-.4,-.3,-.2,0,.2): print(r, round(fl.difference(w.buffer(r)).symmetric_difference(W).area,1))
    g=fl.difference(w); print('floor-walls minus ways',g.difference(W).area,'ways minus',W.difference(g).area)
    for p in sorted(getattr(W.difference(g),'geoms',[]),key=lambda p:-p.area)[:4]: print([round(x,1) for x in p.bounds],p.area)
    for p in sorted(getattr(g.difference(W),'geoms',[]),key=lambda p:-p.area)[:8]: print([round(x,1) for x in p.bounds],p.area)

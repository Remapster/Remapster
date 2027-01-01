import sys; sys.path.insert(0,'scratch')
from ways import *
W=poly(C['ways-west'][1]); fl=poly(D['floor-100'][1]); g=recipe(fl,.05)
print('valid',W.is_valid,W.area,g.area)
ink=W.intersection(walls.buffer(-.12)); pale=g.difference(W).buffer(-.05)
for n,x in (('over ink',ink),('pale',pale),('W not g',W.difference(g).buffer(-.05))):
    ps=sorted([p for p in getattr(x,'geoms',[x]) if p.area>.05],key=lambda p:-p.area)
    print(n,len(ps))
    for p in ps[:25]: print('  ',[round(v,1) for v in p.bounds],round(p.area,2))

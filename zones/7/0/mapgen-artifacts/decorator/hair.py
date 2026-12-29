import sys; sys.path.insert(0,'scratch')
from tor import *; from gaps import ink,poly
B=box(772,960,792,972); I=ink(); F=dict(all_floor())['floor-100']
for f in ('scratch/decor.r0.svg','out/decor.svg'):
    w=poly(re.search(r'<path id="ways-west"[^>]* d="([^"]*)"',open(f).read())[1]).intersection(B)
    print(f,[([round(v,2) for v in p.bounds],round(p.area,2)) for p in getattr(w,'geoms',[w])])
i=I.intersection(B); print('ink',[([round(v,1) for v in p.bounds],len(p.interiors)) for p in getattr(i,'geoms',[i])])
f=F.intersection(B); print('floor',[([round(v,1) for v in p.bounds],round(p.area,1)) for p in getattr(f,'geoms',[f])])

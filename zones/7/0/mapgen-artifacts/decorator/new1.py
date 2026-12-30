import sys; sys.path.insert(0,'scratch')
from tor import *
T=load(); tor=unary_union(list(T.values())); F=unary_union([g for _,g in all_floor()])
env=tor.buffer(12).envelope
gaps=[g for g in env.difference(F).geoms if g.area>.01 and g.distance(tor)<.01]
print(len(T),'tor floors',round(tor.area),len(gaps))
for g in sorted(gaps,key=lambda g:-g.area):
    n=g.difference(g.buffer(-.5).buffer(.52)); 
    parts=[p for p in getattr(n,'geoms',[n]) if p.area>.05]
    print([round(v,1) for v in g.bounds],'area',round(g.area,2),'holes',len(g.interiors),'thin',round(sum(p.area for p in parts),1),len(parts))
A=dict(all_floor()); print({k:round(g.intersection(tor).area,2) for k,g in A.items() if k not in T and g.intersection(tor).area>.01})
import itertools
print('overlaps',[(a,b,round(T[a].intersection(T[b]).area,2)) for a,b in itertools.combinations(T,2) if T[a].intersection(T[b]).area>.02])

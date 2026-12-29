import sys; sys.path.insert(0,'scratch')
from tor import *
A=all_floor(); B=box(1238,1014,1392,1192)
P=load(); F=unary_union([g for _,g in A]); 
print([ (i,round(g.area),g.bounds) for i,g in A if g.intersects(B) and i not in P])
tor=unary_union(list(P.values()))
gap=B.difference(F); 
gs=sorted(getattr(gap,'geoms',[gap]),key=lambda g:-g.area)
for g in gs[:14]: print('gap',round(g.area,1),[round(v) for v in g.bounds])
print(len(gs),'tor floor',tor.area)
small=[g for i,g in P.items() if i!='floor-301']; S=unary_union(small)
for w in (.2,.3,.5,.75,1,1.5): print('half-width',w,'floor left', round(tor.buffer(-w).area/tor.area,2),'ledges left',round(S.buffer(-w).area/S.area,2))
G=unary_union(gs)
for w in (.1,.2,.3,.5,.75,1,1.5,2): print('gap wider than',2*w, round(G.buffer(-w).buffer(w).area/G.area,2))

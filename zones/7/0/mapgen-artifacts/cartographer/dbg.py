s=open('scratch/build.py').read();i=s.index("cuts=unary_union(");exec(s[:i])
from shapely.geometry import LineString as L
for c in CUT: print(c,[ [tuple(round(v,1) for v in p) for p in l.coords] for l in lines(L(c).intersection(full))])
for q in polys(full.difference(unary_union([L(c).buffer(.05) for c in CUT]))): print(round(q.area),[round(v) for v in q.bounds])

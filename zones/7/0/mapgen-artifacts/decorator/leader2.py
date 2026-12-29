import sys; sys.path.insert(0,'scratch')
src=open('scratch/leader.py').read().split("end=(1571")[0]; exec(src)
P=load(); T=unary_union(list(P.values())); top=P['floor-301']; e=(1571,926); R=[]
for x in range(1330,1362,3):
  for y in range(1042,1104,3):
    c=top.boundary.distance(Point(x,y))
    if not top.contains(Point(x,y)) or c<8: continue
    for bx in range(1400,1548,2):
        a=score([(x,y),(bx,926),e]); R.append((a[0]*12+a[1]-c,a,round(c,1),(x,y),bx))
        for by in range(1040,1100,20):
            if abs(by-y)<2: a=score([(x,y),(bx,y),e]); R.append((a[0]*12+a[1]-c,a,round(c,1),(x,y),(bx,y)))
R.sort(key=lambda r:r[0]); print(*R[:12],sep='\n')

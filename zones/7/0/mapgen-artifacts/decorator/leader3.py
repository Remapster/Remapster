import sys; sys.path.insert(0,'scratch')
exec(open('scratch/leader.py').read().split("end=(1571")[0])
P=load(); top=P['floor-301']; e=(1571,926); R=[]
AN=al.buffer(4); shapely.prepare(AN)
def sc(p):
    L=LineString(p); x=al.intersection(L); n=0 if x.is_empty else len(getattr(x,'geoms',[x]))
    y=L.intersection(AN); return n, round(max([g.length for g in getattr(y,'geoms',[y])] or [0]),1), round(y.length)
print('now',sc([(1342,1063),(1460,926),e]))
for x in range(1322,1362,2):
  for y in range(1040,1104,2):
    c=top.boundary.distance(Point(x,y))
    if c<7 or not top.contains(Point(x,y)): continue
    for bx in range(1380,1548,2):
        a=sc([(x,y),(bx,926),e]); R.append((a[0]*12+a[1]+a[2],a,round(c,1),(x,y),bx))
R.sort(key=lambda r:r[0]); print(*R[:10],sep='\n')

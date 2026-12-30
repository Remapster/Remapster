import sys;sys.path.insert(0,'scratch')
from clear import *
for i,xs,ys in(('tree.7',range(0,13),range(-3,4)),('tree.11',range(-4,5),range(0,13)),('tree.15',range(-10,1),range(0,13)),('tree.40',range(0,14),range(-14,8))):
    r=[]
    for dx in xs:
        for dy in ys:
            s=affinity.translate(trees[i],dx,dy)
            o={j:s.distance(u) for j,u in trees.items() if j!=i}
            if i=='tree.40': o41=o.pop('tree.41')
            else:o41=99
            m=(s.distance(R),s.distance(W),s.distance(L),min(o.values()),o41)
            if m[0]>=2.5 and m[1]>4 and m[2]>4 and m[3]>=1.5: r.append((dx*dx+dy*dy,dx,dy,[round(v,1) for v in m]))
    print(i,*sorted(r,key=lambda q:q[0])[:4],sep='\n  ')
    if i=='tree.40': print('no overlap',sorted([q for q in r if q[3][4]>=1],key=lambda q:q[0])[:3])
print('---7')
for dx in range(3,11):
    for dy in range(-3,8):
        s=affinity.translate(trees['tree.7'],dx,dy);m=(s.distance(R),s.distance(L))
        if min(m[0],m[1]-1.5)>=2: print(dx,dy,[round(v,1) for v in m])
print('---41')
r=[]
for ax in range(5,9):
  for ay in range(-6,3):
    a=affinity.translate(trees['tree.40'],ax,ay)
    if a.distance(R)<2.5 or a.distance(trees['tree.38'])<1.5: continue
    for dx in range(0,14):
      for dy in range(-4,22):
        s=affinity.translate(trees['tree.41'],dx,dy)
        if s.distance(L)>=3.5 and s.distance(W)>4 and s.distance(a)>=1 and s.distance(trees['tree.38'])>1.5: r.append((dx*dx+dy*dy+ax*ax+ay*ay,ax,ay,dx,dy,round(s.distance(L),1),round(s.distance(a),1)))
print(*sorted(r)[:6],sep='\n')

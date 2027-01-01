# cluster the remaining drops
import re
P=[]
for l in open('scratch/finish.txt'):
    m=re.search(r'([\d.]+) yalm down \((\S+) to (\S+)\), ([\d.]+) long\s+\((\d+), (\d+)\) -> \((\d+), (\d+)\)',l)
    if m: P.append(tuple(map(float,m.groups())))
print(len(P)); C=[]
for p in P:
    hit=[c for c in C if any(abs(p[4]-q[4])<14 and abs(p[5]-q[5])<14 for q in c)]
    n=[p]
    for c in hit: n+=c; C.remove(c)
    C.append(n)
for c in sorted(C,key=lambda c:-len(c)):
    xs=[q[i] for q in c for i in(4,6)]; ys=[q[i] for q in c for i in(5,7)]
    print(len(c),'max',max(q[0] for q in c),'box',min(xs),min(ys),max(xs),max(ys))

import re
L=[]
for l in open('scratch/drops.txt'):
    if 'runs just off' in l: break
    m=re.search(r'([\d.]+) yalm down.*?, ([\d.]+) long\s+\((\d+), (\d+)\) -> \((\d+), (\d+)\)',l)
    if m: L.append((float(m[1]),float(m[2]),*map(int,m.groups()[2:])))
print(len(L)); print(sorted(L,key=lambda t:-t[1])[:25])
import collections
c=collections.Counter()
for t in L: c[(t[2]//24*24,t[3]//24*24)]+=t[1]
print(c.most_common(25))

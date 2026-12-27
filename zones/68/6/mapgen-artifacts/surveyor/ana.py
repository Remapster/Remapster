import re
from collections import defaultdict
cur=None;D={}
for l in open('scratch/grid-probe.txt'):
    m=re.match(r'probe .*at \((.*?), (.*?)\)',l)
    if m: cur=(float(m[1]),float(m[2]));D[cur]=[];continue
    m=re.match(r'  (\w+) \| (\d) \| (-?[\d.]+) \| (\w+)',l)
    if m: D[cur].append((float(m[3]),int(m[2]),m[4]))
for k,v in sorted(D.items(),key=lambda t:(t[0][1],t[0][0])):
    v.sort(); g=[]
    for h,l,s in v:
        if g and h-g[-1][1]<=1.0: g[-1][1]=h; g[-1][2].add(l)
        else: g.append([h,h,{l}])
    print(k,' '.join(f'[{a}..{b} L{"".join(map(str,sorted(c)))}]' for a,b,c in g))

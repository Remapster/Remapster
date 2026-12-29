import re
d={}
for l in open('scratch/grid.txt'):
    m=re.match(r'^(\d+) (\d+) \| (.*?) \|',l)
    if not m: continue
    d[int(m[1]),int(m[2])]=re.findall(r'(-?\d+\.\d) to (-?\d+\.\d)|(-?\d+\.\d)',m[3])
us=range(208,318,4)
print('    '+''.join(f'{u:>5}' for u in us))
for v in range(224,320,4):
    r=''
    for u in us:
        x=[float(a or c) for a,b,c in d.get((u,v),[])]
        r+=f'{min(x):5.1f}' if x else '    .'
    print(v,r)

import re
pts=[];cur=None
for l in open('scratch/probe_grid.txt'):
    m=re.match(r'probe .* at \(([\d.]+), ([\d.]+)\)',l)
    if m: cur=(float(m[1]),float(m[2]),{}); pts.append(cur); continue
    m=re.match(r'\s+main \| (\d+) \| (-?[\d.]+) \| (\w+) \| (\d+)',l)
    if m: cur[2][float(m[2])]=cur[2].get(float(m[2]),0)+int(m[4])
print('x y : clusters lo..hi(n)')
for x,y,h in pts:
    hs=sorted(h); cl=[]
    for v in hs:
        if cl and v-cl[-1][1]<1.2: cl[-1][1]=v; cl[-1][2]+=h[v]
        else: cl.append([v,v,h[v]])
    print(f'{x:.0f} {y:.0f}: '+' '.join(f'{a:.1f}..{b:.1f}({n})' for a,b,n in cl))

import re
cur=None;d={}
for l in open('scratch/probe.txt'):
    m=re.match(r'probe .* at \(([\d.]+), ([\d.]+)\)',l)
    if m: cur=(float(m[1]),float(m[2]));d[cur]=[];continue
    m=re.match(r'\s+main \| (\d) \| (-?[\d.]+) \| (\w+)',l)
    if m: d[cur].append((int(m[1]),float(m[2]),m[3]))
for (a,b,c,e) in [(237,193,247,203),(269,224,279,234),(280,198,290,208)]:
    print(a,b)
    for y in range(b,e+1):
        row=[]
        for x in range(a,c+1):
            s=d.get((float(x),float(y)),[])
            l0=[h for k,h,_ in s if k==0];l1=[h for k,h,st in s if k>0 ]
            row.append((f"{max(l0):.0f}" if l0 else '.')+'/'+(f"{min(l1):.0f}" if l1 else '.'))
        print(y,' '.join(f'{r:>8}' for r in row))

import re,collections
cnt=collections.defaultdict(list)
for l in open('scratch/grid.txt'):
    m=re.match(r'([\d.]+) ([\d.]+) \|(.*?)\| ',l)
    if not m or 'untargeted' not in m[3]: continue
    u=[];o=[]
    for part in m[3].split(','):
        n=[float(t) for t in re.findall(r'-?\d+\.\d|-?\d+(?= |$)',part)]
        (u if 'untargeted' in part else [] if 'not floor' in part else o).extend(n)
    cnt[(int(float(m[1])//4*4),int(float(m[2])//4*4))].append((min(u),max(u),max(o) if o else None))
for k,v in sorted(cnt.items(),key=lambda t:-len(t[1])):
    print(k,len(v)*.25,'roof',min(a[0] for a in v),max(a[1] for a in v),'floor max',max([a[2] for a in v if a[2] is not None],default=None))

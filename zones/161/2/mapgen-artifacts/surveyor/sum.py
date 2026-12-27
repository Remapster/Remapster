import re,collections
at=None;c=collections.Counter();d=collections.Counter()
for l in open('scratch/probe.txt'):
    m=re.match(r'probe .* at \((\S+), (\S+)\)',l)
    if m: at=(float(m[1]),float(m[2]));continue
    m=re.match(r'  main \| (\d) \| ([-\d.]+) \| (\w[\w ]*?) +\| (\d+)',l)
    if m and m[3] in('untargeted','hidden'):
        c[(m[3],int(at[0]//12*12),int(at[1]//12*12),int(float(m[2])//2*2))]+=int(m[4])/100
        d[m[3]]+=int(m[4])/100
print(d)
for k,v in c.most_common(45):print(round(v,1),*k)

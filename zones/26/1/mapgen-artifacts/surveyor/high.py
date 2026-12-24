import re,collections
p=None;c=collections.defaultdict(lambda:collections.Counter())
for l in open('scratch/probe.txt'):
    m=re.search(r'at \((\S+), (\S+)\)',l)
    if m:p=(float(m[1]),float(m[2]))
    m=re.match(r'\s+main \| (\d) \| ([\d.]+) \| (.+?) \| (\d+)',l)
    if m and float(m[2])>41.5:c[int(float(m[2])*2)/2][p]+=int(m[4])
for h in sorted(c):print(h,sum(c[h].values()),[(k,n) for k,n in c[h].most_common(9)])

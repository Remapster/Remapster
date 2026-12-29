import sys,re,math
p=[]
for l in sys.stdin:
    m=re.match(r'^([\d.]+) ([\d.]+) \| (.*?) \| h ([-\d.]+)',l)
    if m: p.append((float(m[1]),float(m[2]),float(m[4]),'unreached' in m[3]))
print(sys.argv[1],' '.join(f'{a[2]:.1f}' for a in p))
print('   slope:',' '.join(f'{math.degrees(math.atan((b[2]-a[2])/1.0)):.0f}' for a,b in zip(p,p[1:])))

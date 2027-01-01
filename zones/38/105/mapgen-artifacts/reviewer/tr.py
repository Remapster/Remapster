import re
b=open('brief.md').read(); b=b[b.index('## Not floor'):]
P=[((int(a)+int(c))/2,(int(e)+int(d))/2) for a,e,c,d in re.findall(r'\((\d+), (\d+)\) to \((\d+), (\d+)\)',b)]
s=open('decor.svg').read()
T=[(int(a),int(c)) for a,c in re.findall(r'id="(?:tree|rock)-(\d+)-(\d+)"',s)]
print(len(T))
for p in P:
    m=min(((p[0]-t[0])**2+(p[1]-t[1])**2)**.5 for t in T)
    if m>32: print(p,round(m))

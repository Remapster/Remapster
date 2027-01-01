import re
from shapely.geometry import Polygon
t=open('out/drawing.svg').read()
pts=lambda s:[tuple(map(int,q)) for q in re.findall(r'(-?\d+),(-?\d+)',s)]
sa=lambda p:sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))
rocks=[(m[1],pts(m[2])) for m in re.finditer(r'<path id="(ledge-[^"]*)"[^>]* d="([^"]*Z)"',t)]
n=0
for i in (4,5,6):
    m=re.search(r'<path id="floor-%d"[^>]* d="([^"]*)"'%i,t)
    sub=[pts(s) for s in re.split('(?=M)',m[1]) if s.strip()]
    sub.sort(key=lambda p:-abs(sa(p)));o=sub[0]
    print(i,[sa(p)>0 for p in sub])
    P=Polygon(o,sub[1:]);add=''
    for name,p in rocks:
        if P.contains(Polygon(p)):
            if (sa(p)>0)==(sa(o)>0):p=p[::-1]
            add+=' M'+' L'.join('%d,%d'%q for q in p)+' Z';n+=1
        elif P.intersects(Polygon(p)):print('crosses',i,name)
    t=t[:m.end(1)]+add+t[m.end(1):]
print(n,'of',len(rocks))
open('out/drawing.svg','w').write(t)

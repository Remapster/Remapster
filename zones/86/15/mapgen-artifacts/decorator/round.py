import re,subprocess
s=open('out/decor.svg').read()
for n in('northeast','south','northwest'):
    d=re.search(rf'id="pond-{n}-edge".*? d="([^"]+)"',s).group(1)
    P=[tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',d)]
    o=f'M{P[0][0]:g},{P[0][1]:g}'
    for a,b,c in zip(P,P[1:],P[2:]):
        def to(q):
            L=((q[0]-b[0])**2+(q[1]-b[1])**2)**.5;t=min(4,L/2)/L
            return f'{b[0]+(q[0]-b[0])*t:.1f},{b[1]+(q[1]-b[1])*t:.1f}'
        o+=f' L{to(a)} Q{b[0]:g},{b[1]:g} {to(c)}'
    o+=f' L{P[-1][0]:g},{P[-1][1]:g}'
    s=s.replace(f'd="{d}"',f'd="{o}"')
open('out/decor.svg','w').write(s)

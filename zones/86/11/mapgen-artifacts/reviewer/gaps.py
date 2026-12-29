import re,math
s=open('map.svg').read()
V=[]
i=s.index('id="walls.gen.L0"')
for m in re.finditer(r'class="rm-f-ink" d="([^"]*)"',s[i:]):
    n=[(float(a)*4,float(b)*4) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[1])]
    V.append(n)
def seg(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L)) if L else 0
    return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
def inside(p,P):
    c=False
    for a,b in zip(P,P[1:]+P[:1]):
        if (a[1]>p[1])!=(b[1]>p[1]) and p[0]<(b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c=not c
    return c
for m in re.finditer(r'id="(stairs\.[a-z]+-\d)"[^>]* d="M([^"]*)"',open('decor.svg').read()):
    q=[tuple(map(float,x.split(','))) for x in m[2].split(' L'.strip()+'') ] if 0 else [tuple(map(float,x)) for x in re.findall(r'([\d.]+),([\d.]+)',m[2])]
    r=[]
    for p in (q[0],q[-1]):
        d=min(seg(p,a,b) for P in V for a,b in zip(P,P[1:]+P[:1]) if math.dist(a,b)<30)
        r.append(f"{p} {0 if any(inside(p,P) for P in V) else round(d,1)}")
    print(m[1],*r)

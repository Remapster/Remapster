import re
p='out/decor.svg'; s=open(p).read()
def f(m):
    d=m[2]
    if 'Q' in d: return m[0]
    P=[tuple(map(float,a.split(','))) for a in re.findall(r'[\d.]+,[\d.]+',d)]
    o=[];n=len(P)
    for i in range(n):
        a,b,c=P[i-1],P[i],P[(i+1)%n]
        t=.4
        u=[b[k]+(a[k]-b[k])*t for k in (0,1)]; v=[b[k]+(c[k]-b[k])*t for k in (0,1)]
        o.append(('M' if not i else 'L')+'%.1f,%.1f Q%g,%g %.1f,%.1f'%(*u,*b,*v))
    return m[1]+' '.join(o)+' Z"'
s=re.sub(r'(<path id="lava-[^>]*? d=")([^"]*)"',f,s)
open(p,'w').write(s)

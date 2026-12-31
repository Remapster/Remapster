import re,math
s=open('drawing.svg').read()
def P(i):
    d=re.search(r'id="%s"[^>]*? d="([^"]*)"'%i,s).group(1); return [tuple(map(float,a.split(','))) for a in re.findall(r'[\d.]+,[\d.]+',d)]
def seg(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1]; t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy))); return math.dist(p,(a[0]+t*dx,a[1]+t*dy))
w=P('wall-t3f34b')
for l in ('ledge-tbd88e','ledge-1'):
    q=P(l); print(l)
    for a,b in zip(q,q[1:]):
        n=max(1,int(math.dist(a,b)/3))
        for k in range(n):
            p=(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n); print(' (%.0f,%.0f) %.1f'%(*p,min(seg(p,c,d) for c,d in zip(w,w[1:]))),end='')
    print()

import re,math
p='out/drawing.svg'; s=open(p).read()
def get(i): return re.search(r'<path id="%s"[^>]* d="([^"]*)"'%i,s).group(1)
def pts(d): return [tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',d)]
def put(i,d):
    global s
    old=get(i); a='<path id="%s"'%i; k=s.index(a); j=s.index(' d="'+old,k)+4
    s=s[:j]+d+s[j+len(old):]
def line(P,z=''): return 'M'+' L'.join('%d,%d'%q for q in P)+z
# the gaps
for i,e in (('ledge-ta08ec',(783,1176)),('ledge-t8a06a',(952,1168)),('ledge-tc9679',(1017,1200)),('ledge-t9022c',(1040,1240))):
    put(i,line(pts(get(i))+[e]))
# the ridge
put('ledge-6','M1488,909 L1545,848')
P=pts(get('wall-tefd77')); assert P[-1]==(1485,906); put('wall-tefd77',line(P[:-1]+[(1488,909)]))
P=pts(get('wall-300')); assert P[0]==(1485,906); put('wall-300',line([(1488,909)]+P[1:]))
# floor-1
rings=[pts(r) for r in re.findall(r'M[^MZ]*Z',get('floor-1'))]
def L(*ids):
    o=[]
    for i in ids:
        for q in pts(get(i)):
            if not o or o[-1]!=q: o.append(q)
    return o
def near(R,q):
    # index of the edge q lies on
    best=None
    for k in range(len(R)):
        a,b=R[k],R[(k+1)%len(R)]; dx,dy=b[0]-a[0],b[1]-a[1]; n=dx*dx+dy*dy
        t=0 if n==0 else max(0,min(1,((q[0]-a[0])*dx+(q[1]-a[1])*dy)/n))
        d=math.dist(q,(a[0]+t*dx,a[1]+t*dy))
        if best is None or d<best[0]-1e-9: best=(d,k,t)
    return best
def area(R): return sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(R,R[1:]+R[:1]))/2
def splice(R,C,bigger):
    """put line C in place of the part of ring R between C's ends"""
    a=near(R,C[0]); b=near(R,C[-1]); print('  ends off the ring by %.1f %.1f'%(a[0],b[0]))
    n=len(R); out=[]
    for x,y,c in ((a,b,C),(b,a,C[::-1])):
        # keep ring from y forward to x, then c
        keep=[]; k=(y[1]+1)%n
        while True:
            keep.append(R[k]); 
            if k==x[1]: break
            k=(k+1)%n
        q=[v for v in keep if v not in(c[0],c[-1])]+list(c)
        out.append(q)
    out.sort(key=lambda r:abs(area(r))); print('  areas',[abs(area(r)) for r in out],'was',abs(area(R)))
    return out
def doit(C,hole):
    c=[(max(near(R,C[0])[0],near(R,C[-1])[0]),k) for k,R in enumerate(rings)]; k=min(c)[1]
    o=splice(rings[k],C,hole); rings[k]=o[-1]; print('ring',k)
doit(L('ledge-2'),1)
doit(L('ledge-t8a06a','ledge-tc9679','ledge-t9022c','ledge-1'),0)
doit(L('ledge-ta08ec','ledge-3'),0)
doit(L('ledge-301'),0)
# the ridge corner
for R in rings:
    for k,q in enumerate(R):
        if q==(1485,906): R[k]=(1488,909); print('ridge corner moved')
put('floor-1',' '.join(line(R,'Z') for R in rings))
open(p,'w').write(s)

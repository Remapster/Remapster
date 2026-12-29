import re,math
s=open('drawing.svg').read()
segs=[]
for m in re.finditer(r'<path id="((?:wall|ledge)-\d+)"[^>]*?d="([^"]+)"',s):
    p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',m[2])]
    if 'Z' in m[2]: p.append(p[0])
    for a,b in zip(p,p[1:]): segs.append((m[1],a,b))
pts=[]
for i,a,b in segs:
    n=max(1,int(math.dist(a,b)))
    for k in range(n+1): pts.append((a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n,i))
S=[(14.6,54),(15,44),(9,44),(1.6,41),(7.2,30.8),(4.6,31),(10.4,20.8),(8,21),(13.4,11.8),(11.5,12),(16,2)]
S=S+[(32-x,y) for x,y in S[::-1]]
def ins(x,y,P):
    r=False
    for (a,b),(c,d) in zip(P,P[1:]+P[:1]):
        if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a: r=not r
    return r
def sd(px,py,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((px-a[0])*dx+(py-a[1])*dy)/((dx*dx+dy*dy) or 1)))
    return math.hypot(px-a[0]-t*dx,py-a[1]-t*dy)
def clear(x,y,k):
    P=[(x+(u-16)*k,y+(v-54)*k) for u,v in S];m=99;who=set()
    for a,b,i in pts:
        if abs(a-x)>25 or not -65<b-y<12: continue
        d=-1 if ins(a,b,P) else min(sd(a,b,p,q) for p,q in zip(P,P[1:]+P[:1]))
        if d<2.5: who.add(i)
        m=min(m,d)
    return m,who
for t in [(868,1051),(977,996),(1016,1064),(1022,1182),(1057,990),(1166,996),(1182,1054)]:
    for k in (.9,1):
        c,w=clear(*t,k)
        L=[p for p in pts if abs(p[0]-t[0])<50 and abs(p[1]-t[1])<100]
        cand=sorted((math.hypot(i,j),i,j) for i in range(-24,25) for j in range(-10,40))
        full,pts=pts,L
        best=next(((round(q,1),t[0]+i,t[1]+j) for q,i,j in cand if clear(t[0]+i,t[1]+j,k)[0]>=2.5),None)
        pts=full
        print(t,k,round(c,1),sorted(w),'nearest clear',best)

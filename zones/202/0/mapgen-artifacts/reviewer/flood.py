import json,math,heapq
H={}
def walk(o):
    if isinstance(o,dict):
        return o
for n in 'abc':
    d=json.load(open(f'scratch/{n}.json'))
    if isinstance(d,list): d=d[0]
    us=d.get('us') or d.get('u') or d.get('columns'); vs=d.get('vs') or d.get('v') or d.get('rows')
    g=next(x for k,x in d.items() if k not in('box','step','u','v') and x and not isinstance(x,str))
    while isinstance(g,dict): g=list(g.values())[0]
    for j,v in enumerate(vs):
        for i,u in enumerate(us):
            if g[j][i] is not None: H[u,v]=g[j][i]
print(len(H))
# least steepest gradient needed: plane fit in 5x5 window (8 px)
def slope(u,v):
    P=[(a*2,b*2,H[u+2*a,v+2*b]) for a in range(-2,3) for b in range(-2,3) if (u+2*a,v+2*b) in H]
    if len(P)<15: return 90
    n=len(P);mu=sum(p[0] for p in P)/n;mv=sum(p[1] for p in P)/n;mz=sum(p[2] for p in P)/n
    a=sum((p[0]-mu)**2 for p in P);b=sum((p[1]-mv)**2 for p in P);c=sum((p[0]-mu)*(p[1]-mv) for p in P)
    x=sum((p[0]-mu)*(p[2]-mz) for p in P);y=sum((p[1]-mv)*(p[2]-mz) for p in P)
    D=a*b-c*c; gx=(x*b-y*c)/D;gy=(y*a-x*c)/D
    return math.degrees(math.atan(20*math.hypot(gx,gy)))
S={k:slope(*k) for k in H}
def best(cost):
    st=(1056,1494) if (1056,1494) in H else min(H,key=lambda k:abs(k[0]-1056)+abs(k[1]-1494))
    B={st:0};q=[(0,st)];par={}
    while q:
        c,k=heapq.heappop(q)
        if c>B[k]: continue
        for a in(-2,0,2):
            for b in(-2,0,2):
                n=(k[0]+a,k[1]+b)
                if n in H and n!=k:
                    m=max(c,cost(k,n))
                    if m<B.get(n,999): B[n]=m;par[n]=k;heapq.heappush(q,(m,n))
    return B,par
B,p=best(lambda k,n:S[n])
for t in [(1030,1550),(1110,1570),(1140,1540),(1170,1530),(1120,1550)]:
    print('surface',t,H.get(t),round(B.get(t,-1),1))
    k=t;w=max((t,),key=lambda z:S[z])
    path=[t]
    while k in p: k=p[k];path.append(k)
    w=max(path,key=lambda z:S[z]);print('  worst at',w,H[w])

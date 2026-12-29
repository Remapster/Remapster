import json,heapq,math
F={tuple(k):v for k,v in json.load(open("scratch/shelf.json"))};S=.25
st=(262.,272.);h0=min(F[st]);best={(st,h0):0};q=[(0,st,h0)];par={}
while q:
    d,p,h=heapq.heappop(q)
    if d>best[(p,h)]:continue
    for a in(-S,0,S):
        for b in(-S,0,S):
            n=(p[0]+a,p[1]+b)
            if n==p or n not in F:continue
            for k in F[n]:
                s=max(d,(k-h)/(2.5*math.hypot(a,b)))
                if s<best.get((n,k),9e9):best[(n,k)]=s;par[(n,k)]=(p,h);heapq.heappush(q,(s,n,k))
D=lambda s:math.degrees(math.atan(s))
for lo in(2,3,4,5,5.5,6,7,8,9):
    c=[(s,x) for x,s in best.items() if lo<=x[1]<=lo+1.0]
    if c: s,x=min(c); print(lo,"yalm: gentlest worst slope %.0f deg at"%D(s),x)
for deg in(20,25,30,35,40,45,50): 
    r=[x for x,s in best.items() if D(s)<=deg]; print(deg,"deg: highest %.1f"%max(x[1] for x in r),"nodes >=5:",sum(x[1]>=5 for x in r),"| exits box edge high:",sorted({(x[0],round(x[1],1)) for x in r if x[1]>5 and (x[0][0] in(260,274) or x[0][1]==286)})[:4])
def path(x):
    o=[x]
    while x in par:x=par[x];o.append(x)
    return o[::-1]
for lo in(5.5,8):
    x=min((s,x) for x,s in best.items() if x[1]>=lo)[1]
    pr=path(x);print("PATH",lo);print(" ".join("%.2f,%.2f:%.1f"%(*a[0],a[1]) for a in pr if a[1]>.2))
print("\n   u: "+" ".join("%5.1f"%(262+i*.5) for i in range(25)))
for j in range(8,61,2):
    v=271+j*S;print("%.1f"%v," ".join("%5.1f"%(min(F[(262+i*.5,v)]) if F.get((262+i*.5,v)) else 99) for i in range(25)))

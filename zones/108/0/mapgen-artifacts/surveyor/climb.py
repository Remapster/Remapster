import subprocess,re,heapq,sys,math
x0,y0,x1,y1,s=map(float,sys.argv[1:6]); sx,sy=map(float,sys.argv[6:8])
nx=int((x1-x0)/s)+1; ny=int((y1-y0)/s)+1
P=[(x0+i*s,y0+j*s) for j in range(ny) for i in range(nx)]
H={}
for k in range(0,len(P),300):
    a=[f"{c:.2f}" for p in P[k:k+300] for c in p]
    o=subprocess.run(["./mg","extract","probe","108/0","--trim","field","--at"]+a,capture_output=True,text=True)
    for l in o.stdout.splitlines():
        m=re.match(r"([\d.]+) ([\d.]+) \|.*\| h (-?[\d.]+)",l)
        if m: H[(round((float(m[1])-x0)/s),round((float(m[2])-y0)/s))]=float(m[3])
print("points",len(P),"heights",len(H), o.stderr[-300:])
st=min((k for k in H if 0<k[0]<nx-1 and 0<k[1]<ny-1),key=lambda k:H[k]); best={st:0}; par={}; q=[(0,st)]
while q:
    b,c=heapq.heappop(q)
    if b>best[c]: continue
    for dx in(-1,0,1):
        for dy in(-1,0,1):
            n=(c[0]+dx,c[1]+dy)
            if n==c or n not in H: continue
            g=math.degrees(math.atan(max(0,H[n]-H[c])/(math.hypot(dx,dy)*s*5)))
            v=max(b,g)
            if v<best.get(n,99): best[n]=v; par[n]=c; heapq.heappush(q,(v,n))
print("start h",H[st]); print("rows y; each cell height/steepest climb needed, deg")
t=2
for j in range(0,ny,t):
    print(f"{y0+j*s:6.1f}"," ".join(f"{H[(i,j)]:3.0f}/{best.get((i,j),99):2.0f}" if (i,j) in H else "  -   " for i in range(0,nx,t)))

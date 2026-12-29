s=open('scratch/flood2.py').read()
a=s.index('R=[(a,b)')
s=s[:a]+'''
# where does it climb? BFS tree with crossings of h=3..5 ; strict variants
def run(rad,climb,block=None):
    R=[(a,b) for a in range(-rad,rad+1) for b in range(-rad,rad+1) if 0<a*a+b*b<=rad*rad]
    seen=np.zeros((n,n),bool); par={}
    a,b=i0(238,262); q=deque((x+a-10,y+b-10) for x,y in zip(*[k.tolist() for k in np.where(W0[a-10:a+10,b-10:b+10])]))
    for k in q: seen[k]=1
    while q:
        c=q.popleft()
        for da,db in R:
            A,B=c[0]+da,c[1]+db
            if 0<=A<n and 0<=B<n and W0[A,B] and not seen[A,B] and (block is None or not block[A,B]) and abs(g[A,B]-g[c])<=climb: seen[A,B]=1;par[A,B]=c;q.append((A,B))
    return seen,par
uv=lambda k:(round(200+k[1]*.1,1),round(207.5+k[0]*.1,1),round(float(g[k]),1))
for rad,climb in((1,.3),(1,.5),(1,1.0),(2,.5),(3,.5),(3,1.0)):
    block=np.zeros((n,n),bool); out=[]
    s0,p=run(rad,climb); 
    for it in range(12):
        s0,p=run(rad,climb,block)
        t=[k for k in p if g[k]>6 and g[k]<11]
        if not t: break
        k=t[0]; path=[k]
        while k in p: k=p[k]; path.append(k)
        path=path[::-1]
        i=max(j for j,k in enumerate(path) if g[k]<3)
        out.append((uv(path[i]),uv(path[min(i+(len(path)-i)//2,len(path)-1)]),uv(path[-1]),round((s0&(g>5)).sum()*.01)))
        m=path[i]; yy_,xx_=np.ogrid[:n,:n]; block|=(yy_-m[0])**2+(xx_-m[1])**2<15**2
    print(rad,climb,len(out)); [print('   ',o) for o in out]
'''
open('scratch/flood3.py','w').write(s)

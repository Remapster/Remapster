import subprocess,heapq
r=subprocess.run(['./mgpy','measure.py','grid','886','1011','908','1057','--step','1'],capture_output=True,text=True).stdout.splitlines()
us=[int(x) for x in r[1].split()[3:]];g={}
for l in r[2:]:
    p=l.split();v=int(p[0])
    for u,x in zip(us,p[1:]):
        if x!='-': g[u,v]=float(x)
def mm(vs,ve,diag=True):
    h=[(0,(u,vs),(-1,-1)) for u in us if (u,vs) in g and g[u,vs]<-55.5];best={};pre={}
    heapq.heapify(h)
    while h:
        c,p,q=heapq.heappop(h)
        if p in best: continue
        best[p]=c;pre[p]=q
        if p[1]==ve:
            path=[];
            while p!=(-1,-1): path.append((p,g[p]));p=pre[p]
            return c,path[::-1]
        for a in(-1,0,1):
            for b in(-1,0,1):
                n=(p[0]+a,p[1]+b)
                if (a or b) and n in g and n not in best: heapq.heappush(h,(max(c,g[n]-g[p]),n,p))
print('northward climb',mm(1057,1011));print('southward climb',mm(1011,1057))

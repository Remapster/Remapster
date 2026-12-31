import sys;sys.path.insert(0,'.')
import measure,inspect,heapq,numpy as np
r=measure.heights('arena',1030,940,1220,1190)
r=r[0] if isinstance(r,tuple) else r
H=np.array(r,float);print(H.shape)
def way(a,b):
    a=(a[1]-940,a[0]-1030);b=(b[1]-940,b[0]-1030)
    best={a:0};q=[(0,0,a)];pr={}
    while q:
        m,l,p=heapq.heappop(q)
        if p==b:break
        if (m,l)>best.get(p,(9e9,0)) if isinstance(best.get(p),tuple) else False: continue
        for d in((1,0),(-1,0),(0,1),(0,-1)):
            n=(p[0]+d[0],p[1]+d[1])
            if not(0<=n[0]<H.shape[0] and 0<=n[1]<H.shape[1]) or np.isnan(H[n]):continue
            k=(max(m,round(H[n]-H[p],2)),l+1)
            if n not in best or (isinstance(best[n],tuple) and k<best[n]):
                best[n]=k;pr[n]=p;heapq.heappush(q,(*k,n))
    path=[];p=b
    while p!=a:path.append(p);p=pr[p]
    path=path[::-1];print('largest rise',m,'len',l)
    print([(c+1030,r+940,round(H[r,c],1)) for r,c in path[::8]])
    prev=a
    for p in path:
        if abs(H[p]-H[prev])>.7:print('  step',(p[1]+1030,p[0]+940),round(H[prev],1),'->',round(H[p],1))
        prev=p
way((1070,960),(1175,1160));way((1175,1160),(1070,960));way((1070,960),(1110,1040));way((1110,1045),(1175,1160))

import sys,heapq,math
sys.path.insert(0,'.')
import numpy as np, measure
def run(box,a,b,name):
    f,k,(ou,ov)=measure.heights('ground',*box)
    f=np.where(np.isnan(f),50,f)
    g=f.copy()
    for _ in range(0):
        p=np.pad(g,1,mode='edge'); g=(p[:-2,1:-1]+p[2:,1:-1]+p[1:-1,:-2]+p[1:-1,2:]+4*p[1:-1,1:-1])/8
    y=0.625*k/2
    d=0.3125
    H,W=g.shape
    ia=(int((a[1]-ov)*k),int((a[0]-ou)*k)); ib=(int((b[1]-ov)*k),int((b[0]-ou)*k))
    best={ia:0}; prev={}; q=[(0,ia)]
    n=3
    while q:
        c,(i,j)=heapq.heappop(q)
        if c>best[(i,j)]: continue
        if (i,j)==ib: break
        for di in(-n,0,n):
            for dj in(-n,0,n):
                if not(di or dj): continue
                I,J=i+di,j+dj
                if not(0<=I<H and 0<=J<W): continue
                s=abs(g[I,J]-g[i,j])/(math.hypot(di,dj)*d)
                m=max(c,s)
                if m<best.get((I,J),9e9): best[(I,J)]=m; prev[(I,J)]=(i,j); heapq.heappush(q,(m,(I,J)))
    # nearest goal
    gl=min((t for t in best if abs(t[0]-ib[0])<=n and abs(t[1]-ib[1])<=n),key=lambda t:best[t])
    path=[gl]
    while path[-1] in prev: path.append(prev[path[-1]])
    w=max(zip(path[1:],path),key=lambda e:abs(g[e[0]]-g[e[1]])/math.hypot(e[0][0]-e[1][0],e[0][1]-e[1][1]))
    print(name,'gentlest crossing slope deg',round(math.degrees(math.atan(best[gl])),1),'steepest at px',round(ou+w[0][1]/k,1),round(ov+w[0][0]/k,1))
    print([(round(ou+j/k),round(ov+i/k),round(float(g[i,j]),1)) for i,j in path[::-1]][::4])
run((890,1186,1050,1318),(1020,1230),(945,1275),'ledge-1')
run((1185,1376,1318,1510),(1225,1430),(1290,1470),'ledge-2')

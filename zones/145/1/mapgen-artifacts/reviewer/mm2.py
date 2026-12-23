# strict walk: every half-px neighbour step, rise over any 2-px (1.25 yalm) stretch of the path kept low
import sys,heapq,math
sys.path.insert(0,'.')
import numpy as np, measure
def run(box,a,b,name):
    f,k,(ou,ov)=measure.heights('ground',*box); f=np.where(np.isnan(f),50,f)
    H,W=f.shape
    # local relief: max-min in 3x3 px-window(0.94 yalm) = true slope proxy
    p=np.pad(f,1,mode='edge'); st=np.stack([p[1+i:1+i+H,1+j:1+j+W] for i in(-1,0,1) for j in(-1,0,1)])
    rel=st.max(0)-st.min(0)
    ia=(int((a[1]-ov)*k),int((a[0]-ou)*k)); ib=(int((b[1]-ov)*k),int((b[0]-ou)*k))
    best={ia:0};prev={};q=[(0,0,ia)]
    while q:
        c,l,t=heapq.heappop(q)
        if t==ib: break
        if (c,l)>best.get(t+('f',),(9e9,0)): continue
        i,j=t
        for di in(-1,0,1):
            for dj in(-1,0,1):
                I,J=i+di,j+dj
                if (di or dj) and 0<=I<H and 0<=J<W:
                    n=(max(c,abs(f[I,J]-f[i,j])),l+1)
                    if n<best.get((I,J,'f'),(9e9,0)): best[(I,J,'f')]=n; prev[(I,J)]=t; heapq.heappush(q,(*n,(I,J)))
    print(name,'largest single 0.31 yalm step on the gentlest route %.2f yalm'%c)
    pa=[t]
    while pa[-1]!=ia: pa.append(prev[pa[-1]])
    pa=pa[::-1]; h=[f[x] for x in pa]
    m=max(range(len(pa)-4),key=lambda i:abs(h[i+4]-h[i]))
    print(' steepest 1.25 yalm stretch', '%.1f'%abs(h[m+4]-h[m]), [(ou+j/k,ov+i/k,round(float(f[i,j]),1)) for i,j in pa[max(0,m-8):m+12]])
run((890,1186,1050,1318),(1020,1230),(945,1275),'ledge-1')
run((1185,1376,1318,1508),(1225,1430),(1290,1470),'ledge-2')

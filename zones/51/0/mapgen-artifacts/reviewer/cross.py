import sys; sys.path[:0]=['.','scratch']
import numpy as np, steep, measure, heapq
from collections import deque
f,k,_=measure.heights('land',300,480,1730,1860)
s=round(0.8*k); g=f[s//2::s,s//2::s]; px=s/k; H,W=g.shape
wall=np.zeros((H,W),bool)
import re
s_=open('drawing.svg').read()
for w,ps in steep.walls.items():
    for p in ps:
        for a,b in zip(p[:-1],p[1:]):
            L=max(1,np.hypot(*(b-a)))
            for t in np.arange(0,1.0001,0.2/L):
                c=a+(b-a)*t; x=int((c[0]-300)/px); y=int((c[1]-480)/px)
                if 0<=x<W and 0<=y<H: wall[y,x]=True
def go(tgt,lim):
    # 0-1 bfs: fewest wall cells crossed
    st=(int((880-480)/px),int((1424-300)/px)); D={st:(0,None)}; dq=deque([(0,st)])
    T=(int((tgt[1]-480)/px),int((tgt[0]-300)/px))
    while dq:
        d,c=dq.popleft()
        if d>D[c][0]: continue
        if c==T: break
        for dy,dx in ((0,1),(1,0),(0,-1),(-1,0)):
            n=(c[0]+dy,c[1]+dx)
            if not(0<=n[0]<H and 0<=n[1]<W) or not abs(g[n]-g[c])<=lim: continue
            nd=d+(1 if wall[n] and not wall[c] else 0)
            if n not in D or nd<D[n][0]:
                D[n]=(nd,c); (dq.append if nd>d else dq.appendleft)((nd,n))
    if T not in D: return None
    out=[];c=T
    while c:
        if wall[c]: out.append((round(300+c[1]*px),round(480+c[0]*px)))
        c=D[c][1]
    return D[T][0],out[::-1][:12]
isl={'H-9/b2':(870,1120),'G-12/d1':(960,1500),'J-10/b3':(1250,1300),'G-7/a2':(800,900),'F-4/a3':(770,530),'H-9/b3':(1000,1200),'H-7/d2':(1088,895),'G-12/b1':(880,1490),'D-12/c4':(530,1580),'M-7/c2':(1670,920),'E-14':(650,1800),'C-8/d4':(420,1070),'K-7':(1407,850),'F-11':(800,1445),'J-9':(1270,1120)}
for n,p in isl.items(): print(n,{l:go(p,l) for l in (0.75,1.0)})

import numpy as np,heapq
L=np.load('scratch/lum.npy'); k=(1187-50)/144
cal={148:-4.31,162:-2.99,193:-0.15,218:2.22,281:8.29,289:9.01}
H=np.interp(L,sorted(cal),[cal[a] for a in sorted(cal)])
H[L>330]=np.nan
u0,u1,v0,v1=[int(x) for x in (50+(203.5-192)*k,50+(330-192)*k,105+(220.5-208)*k,105+(331-208)*k)]
S=2; A=H[v0:v1,u0:u1]; h,w=A.shape; h-=h%S; w-=w%S
B=np.nanmedian(A[:h,:w].reshape(h//S,S,w//S,S).transpose(0,2,1,3).reshape(h//S,w//S,-1),axis=2)
step=S/k*2.5
def U(j,i): return 192+(u0+i*S-50)/k, 208+(v0+j*S-105)/k
si=int(((50+(227-192)*k)-u0)/S); sj=int(((105+(280-208)*k)-v0)/S)
D=np.full(B.shape,np.inf); P={}; D[sj,si]=0; q=[(0,sj,si)]
# slope measured over a run of 3 cells (about 1.9 yalm)
R=3
while q:
    d,j,i=heapq.heappop(q)
    if d>D[j,i]: continue
    for a,b in ((0,1),(1,0),(0,-1),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)):
        y,x=j+a*R,i+b*R
        if 0<=y<B.shape[0] and 0<=x<B.shape[1] and np.isfinite(B[y,x]):
            s=max(0,(B[y,x]-B[j,i])/(R*step*np.hypot(a,b)))
            n=max(d,s)
            if n<D[y,x]-1e-9: D[y,x]=n;P[y,x]=(j,i);heapq.heappush(q,(n,y,x))
hi=(B>6.5)&np.isfinite(D)
ang=np.degrees(np.arctan(D))
print('easiest way up to >6.5: %.0f deg'%ang[hi].min())
for t in (30,35,40,45,50,55,60): print(t,'reached share of hilltops %.2f'%((ang[hi]<=t).mean()), 'of paths(<1.5) %.2f'%((ang[(B<1.5)&np.isfinite(D)]<=t).mean()))
j,i=min(zip(*np.nonzero(hi)),key=lambda c:D[c])
path=[(j,i)]
while path[-1] in P: path.append(P[path[-1]])
for c in path[:14]: print('u %.1f v %.1f'%U(*c),'h %.1f'%B[c],'%.0f'%ang[c])
print('--- separate ways up: ledges, max angle 35, blocked one after another')

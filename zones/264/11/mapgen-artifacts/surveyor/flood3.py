import re,numpy as np
from PIL import Image
from collections import deque
im=np.array(Image.open('views/forest-depth-200-207.5-125.png').convert('RGB')).astype(float)
print(im.shape)
# frame: find plot area from tick layout
H,W=im.shape[:2]
import sys
x0,y0,s=[float(a) for a in sys.argv[1:4]]
lum=im@[.3,.59,.11]
pts=[]
for l in open('scratch/grid.txt'):
    m=re.match(r'^(\d+) (\d+) \|.*?\| h (-?[\d.]+),',l)
    if m:
        u,v,h=int(m[1]),int(m[2]),float(m[3])
        x,y=int(x0+(u-200)*s)+3,int(y0+(v-207.5)*s)+3
        if y<H and x<W: pts.append((lum[y,x],h))
p=np.array(sorted(pts)); print(len(p)); 
c=np.polyfit(p[:,0],p[:,1],3)
for _ in range(4):
    r=abs(np.polyval(c,p[:,0])-p[:,1]); p=p[r<max(.3,np.median(r)*3)]; c=np.polyfit(p[:,0],p[:,1],3)
print('kept',len(p),'median err',np.median(abs(np.polyval(c,p[:,0])-p[:,1])))
h=np.polyval(c,lum); sat=im.max(2)-im.min(2); 
# sample every 0.25 yalm = 0.1 mu
st=s*0.1; n=1250
yy=(y0+np.arange(n)*st).astype(int).clip(0,H-1); xx=(x0+np.arange(n)*st).astype(int).clip(0,W-1)
from numpy import median
g=h[np.ix_(yy,xx)]
i0=lambda u,v:(int((v-207.5)/.1),int((u-200)/.1))

P=np.pad(g,1,mode='edge'); g=np.median(np.stack([P[1+a:n+1+a,1+b:n+1+b] for a in(-1,0,1) for b in(-1,0,1)]),0)
gy,gx=np.gradient(g,0.25); W0=np.hypot(gx,gy)<=np.tan(np.radians(50))
print('walkable cells',W0.sum()*.01,'above5',(W0&(g>5)).sum()*.01)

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

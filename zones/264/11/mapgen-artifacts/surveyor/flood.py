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
for slope in (0.3,0.4,0.6,1.0):
    seen=np.zeros((n,n),bool); q=deque([i0(238,262)]); seen[q[0]]=1
    while q:
        a,b=q.popleft()
        for da,db in((1,0),(-1,0),(0,1),(0,-1)):
            A,B=a+da,b+db
            if 0<=A<n and 0<=B<n and not seen[A,B] and abs(g[A,B]-g[a,b])<=slope: seen[A,B]=1;q.append((A,B))
    z=g[seen]; print(slope,'reached m.u.2',seen.sum()*.01,'above5',(z>5).sum()*.01,'above 3',(z>3).sum()*.01)
    Image.fromarray((seen*255).astype('uint8')).save(f'views/flood{slope}.png')

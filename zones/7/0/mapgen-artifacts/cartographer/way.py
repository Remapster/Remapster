import sys,re,heapq;sys.path[:0]=['.','scratch']
import numpy as np,measure,shapely
from shapely.geometry import Polygon
from torslope import field
svg=sys.argv[1]
b=(1240,1014,1392,1192);f,k,o=measure.heights('land',*b);g,_,_,s=field(f,k,.4);yy,xx=np.mgrid[0:f.shape[0],0:f.shape[1]];X,Y=o[0]+(xx+.5)/k,o[1]+(yy+.5)/k
P=[]
for m in re.finditer(r'<path id="([^"]+)"[^>]*data-layer="floor-L0"[^>]* d="([^"]+)"/>',open(svg).read()):
    r=[[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',z)] for z in m[2].split('M')[1:]];p=Polygon(r[0],[q for q in r[1:] if len(q)>2]).buffer(0)
    if p.intersects(shapely.box(*b)):P.append(p)
U=shapely.union_all(P).buffer(.01);A=shapely.contains_xy(U,X,Y)&np.isfinite(g)
src=(int((1100-o[1])*k),int((1376-o[0])*k));dst=(int((1105-o[1])*k),int((1290-o[0])*k))
Q=[(0,0,src)];D={src:(0,0)};pr={};done=set()
while Q:
    m,l,p=heapq.heappop(Q)
    if p in done:continue
    done.add(p)
    if p==dst:break
    for dy in(-1,0,1):
        for dx in(-1,0,1):
            q=(p[0]+dy,p[1]+dx)
            if q==p or not(0<=q[0]<A.shape[0] and 0<=q[1]<A.shape[1]) or not A[q]:continue
            d=np.hypot(dy,dx);st=round(max(m,abs(g[q]-g[p])/(d*1.25/k)),1);n=(st,l+d)
            if n<D.get(q,(9e9,0)):D[q]=n;pr[q]=p;heapq.heappush(Q,(*n,q))
print('reached',dst in done,'cells',len(done))
if dst in done:
    r=[dst]
    while r[-1]!=src:r.append(pr[r[-1]])
    r=r[::-1];print('steepest along',np.degrees(np.arctan(D[dst][0])).round())
    print(' '.join(f'({X[p]:.0f},{Y[p]:.0f}){g[p]:.0f}' for p in r[::10]))
    for a,c in zip(r[::2],r[2::2]):
        t=abs(g[a]-g[c])/(np.hypot(a[0]-c[0],a[1]-c[1])*1.25/k)
        if t>1:print('steep',f'({X[a]:.1f},{Y[a]:.1f}) {g[a]:.1f}->{g[c]:.1f}',round(np.degrees(np.arctan(t))))

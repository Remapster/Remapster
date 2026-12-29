# where two pieces of the Tor's drawn floor nearly join along a ledge: cheapest way between them that never climbs over 50 degrees along itself
import sys,re,json;sys.path[:0]=['.','scratch']
import numpy as np,measure,shapely,heapq
from scipy import ndimage as nd
from shapely.geometry import Polygon
from torslope import field
b=(1240,1014,1392,1192);f,k,o=measure.heights('land',*b);g,_,_,s=field(f,k,.6);r=field(f,k,.4)[0]
yy,xx=np.mgrid[0:f.shape[0],0:f.shape[1]];X,Y=o[0]+(xx+.5)/k,o[1]+(yy+.5)/k
svg=sys.argv[1] if len(sys.argv)>1 else 'out/drawing.svg'
P=[]
for m in re.finditer(r'<path [^>]*/>',open(svg).read()):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',m[0]))
    if not a['data-layer'].startswith('floor') :continue
    R=[[tuple(map(float,t.split(','))) for t in re.findall(r'-?[\d.]+,-?[\d.]+',z)] for z in a['d'].split('M')[1:]]
    p=Polygon(R[0],[q for q in R[1:] if len(q)>2]).buffer(0)
    if p.intersects(shapely.box(*b)): P.append((a['id'],p))
L=np.zeros(f.shape,int);main=None
U=shapely.union_all([p.buffer(.02) for _,p in P]);cs=[p for p in getattr(U,'geoms',[U])]
for i,p in enumerate(cs,1): L[shapely.contains_xy(p,X,Y)]=i
names={i:[n for n,p in P if p.intersection(c).area>.5*min(p.area,c.area)][:3] for i,c in enumerate(cs,1)}
D=np.full(f.shape,np.inf);own=np.zeros(f.shape,int);pr={};Q=[]
for y,x in np.argwhere(L>0): D[y,x]=0;own[y,x]=L[y,x];heapq.heappush(Q,(0,y,x))
T=np.tan(np.radians(48));links={}
while Q:
    d,y,x=heapq.heappop(Q)
    if d>D[y,x] or d>40:continue
    for dy in(-1,0,1):
        for dx in(-1,0,1):
            if not(dy or dx):continue
            v,u=y+dy,x+dx
            if not(0<=v<f.shape[0] and 0<=u<f.shape[1]) or not np.isfinite(f[v,u]):continue
            l=np.hypot(dy,dx)
            if abs(r[v,u]-r[y,x])>T*l*1.25/k+.12:continue
            if L[v,u] and L[y,x]:
                if L[v,u]!=L[y,x]:links.setdefault((min(L[v,u],L[y,x]),max(L[v,u],L[y,x])),[]).append((0,(y,x),(v,u)))
                continue
            c=l/k*(1+max(0,s[v,u]-50)/6)
            if L[v,u]==0 and d+c<D[v,u]: D[v,u]=d+c;own[v,u]=own[y,x];pr[v,u]=(y,x);heapq.heappush(Q,(d+c,v,u))
            elif own[v,u] and own[v,u]!=own[y,x]:
                a=(min(own[v,u],own[y,x]),max(own[v,u],own[y,x]));links.setdefault(a,[]).append((D[v,u]+d+c,(y,x),(v,u)))
out=[]
def back(p):
    r_=[p]
    while r_[-1] in pr:r_.append(pr[r_[-1]])
    return r_
for a,v in links.items():
    v.sort(key=lambda t:t[0]);took=[]
    for c,p,q in v:
        if any(np.hypot(p[0]-t[0],p[1]-t[1])<6*k for t in took):continue
        took.append(p)
        w=back(p)[::-1]+back(q);sl=[s[t] for t in w[1:-1]] or [0];n=len(w)/k
        if c<22 and len(took)<6: out.append((c,n,np.percentile(sl,90),a,w))
out.sort(key=lambda t:t[0]);J=[]
for c,n,m,a,w in out:
    pts=[(round(float(X[t]),2),round(float(Y[t]),2)) for t in w];h=[float(g[t]) for t in w]
    print(f'{len(J):3d} cost {c:5.1f} long {n:4.1f} slope90 {m:4.0f}  h {h[0]:6.1f} {h[-1]:6.1f}  {pts[0]} -> {pts[-1]}  {names[a[0]]} {names[a[1]]}');J.append(dict(cost=c,slope=float(m),pts=pts,h=h))
json.dump(J,open('scratch/links.json','w'))

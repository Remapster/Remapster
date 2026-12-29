# traces the game map's coast: shortest dark path between waypoints (px of the 2048 map), smoothed, few points
import numpy as np, heapq, json
from PIL import Image
from scipy import ndimage as nd
a=np.asarray(Image.open('gamemap.webp').convert('RGBA')).astype(float)[...,:3]
L=a.mean(2); D=np.clip((nd.gaussian_filter(L,4)-L)/25,0,1)
for k in range(16,512,32):           # take the grid lines out
    for c in (k-1,k,k+1):
        if c<512:
            D[:,c]=np.clip(D[:,c]-nd.median_filter(D[:,c],25),0,1); D[c,:]=np.clip(D[c,:]-nd.median_filter(D[c,:],25),0,1)
C=1/(0.06+D)
N=[(i,j,(i*i+j*j)**.5) for i in(-1,0,1) for j in(-1,0,1) if i or j]
def way(p,q):
    m=7; x0,x1=max(0,min(p[0],q[0])-m),min(511,max(p[0],q[0])+m); y0,y1=max(0,min(p[1],q[1])-m),min(511,max(p[1],q[1])+m)
    d={p:0};b={};h=[(0,p)]
    while h:
        c,u=heapq.heappop(h)
        if u==q:break
        if c>d[u]:continue
        for i,j,l in N:
            v=(u[0]+i,u[1]+j)
            if not(x0<=v[0]<=x1 and y0<=v[1]<=y1):continue
            e=c+l*(C[v[1],v[0]]+C[u[1],u[0]])/2
            if e<d.get(v,1e9): d[v]=e;b[v]=u;heapq.heappush(h,(e,v))
    r=[q]
    while r[-1]!=p:r.append(b[r[-1]])
    return r[::-1]
def snap(p):
    x,y=int(p[0]/4),int(p[1]/4); best=None
    for i in range(-2,3):
        for j in range(-2,3):
            X,Y=x+i,y+j
            if 0<=X<512 and 0<=Y<512:
                s=D[Y,X]-0.08*(i*i+j*j)**.5
                if best is None or s>best[0]:best=(s,(X,Y))
    return best[1]
def rdp(P,t):
    if len(P)<3:return P
    a,b=np.array(P[0],float),np.array(P[-1],float); Q=np.array(P,float)-a; v=b-a; n=np.hypot(*v)
    d=np.abs(Q[:,0]*v[1]-Q[:,1]*v[0])/n if n else np.hypot(Q[:,0],Q[:,1])
    k=int(d.argmax())
    return [P[0],P[-1]] if d[k]<=t else rdp(P[:k+1],t)[:-1]+rdp(P[k:],t)
def line(pts,closed,tol):
    s=[snap(p) for p in pts]
    if closed:s.append(s[0])
    r=[s[0]]
    for p,q in zip(s,s[1:]):
        if p!=q:r+=way(p,q)[1:]
    P=np.array(r,float)*4+2
    if closed:
        P=P[:-1]; P=nd.gaussian_filter1d(P,.8,axis=0,mode='wrap'); k=int(((P-P.mean(0))**2).sum(1).argmax()); P=np.roll(P,-k,0); P=np.vstack([P,P[:1]])
    else:
        e=P[0].copy(),P[-1].copy(); P=nd.gaussian_filter1d(P,.8,axis=0,mode='nearest'); P[0],P[-1]=e
    R=rdp([tuple(p) for p in P],tol); R=[(round(x),round(y)) for x,y in R]
    if closed:R=R[:-1]
    o=[R[0]]
    for p in R[1:]:
        if p!=o[-1]:o.append(p)
    return o
exec(open('scratch/points.py').read())
out={}
for area,n,closed,pts in COAST:
    sz=max(max(p[0] for p in pts)-min(p[0] for p in pts),max(p[1] for p in pts)-min(p[1] for p in pts))
    out[n]=(area,closed,line(pts,closed,1.6 if sz<60 else 2.2))
json.dump(out,open('scratch/coast.json','w'))
print(len(out),'lines',sum(len(v[2]) for v in out.values()),'points')

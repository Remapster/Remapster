import numpy as np,re,heapq,math
from scipy import ndimage as nd
from PIL import Image,ImageDraw
from shapely.geometry import Polygon,LineString
d=np.load('scratch/h.npz');H=d['H'];ok=d['ok'];g=np.minimum(d['g'],1.0)
edge=ok&~nd.binary_erosion(ok)
c=np.maximum(g,edge*0.7)
tr=Image.new('L',(2048,2048));D=ImageDraw.Draw(tr)
for m in re.finditer(r' d="([^"]+)"',open('walls.svg').read()):
    for sp in m[1].split('M')[1:]:
        q=[(float(a),float(b)) for a,b in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sp)]
        if len(q)>1:D.line(q,fill=1)
c=np.maximum(c,np.array(tr)*1.3)
cost=1/(c+0.04)
land=nd.gaussian_filter((ok&(H>-25)).astype(float),7)>.5
ce=land&~nd.binary_erosion(land); ccost=1/(nd.gaussian_filter(ce.astype(float),.7)*2+0.03)
def wire(C,a,b):
    m=14;x0=min(a[0],b[0])-m;x1=max(a[0],b[0])+m+1;y0=min(a[1],b[1])-m;y1=max(a[1],b[1])+m+1
    dist={a:0};pr={};h=[(0,a)]
    while h:
        k,p=heapq.heappop(h)
        if p==b:break
        if k>dist[p]:continue
        for dx in(-1,0,1):
            for dy in(-1,0,1):
                q=(p[0]+dx,p[1]+dy)
                if (dx or dy) and x0<=q[0]<x1 and y0<=q[1]<y1:
                    n=k+C[q[1],q[0]]*math.hypot(dx,dy)
                    if n<dist.get(q,1e9):dist[q]=n;pr[q]=p;heapq.heappush(h,(n,q))
    r=[b]
    while r[-1]!=a:r.append(pr[r[-1]])
    return r[::-1]
def P(s):return [tuple(map(int,t.split(','))) for t in s.split()]
def snap(C,p,r=4):
    best=min(((C[p[1]+dy,p[0]+dx]*(1+.12*math.hypot(dx,dy)),dx,dy) for dx in range(-r,r+1) for dy in range(-r,r+1)))
    return (p[0]+best[1],p[1]+best[2])
def L(s,C=cost,tol=1.3):
    """live-wire through points; '=x,y' keeps the point; '-x,y' keeps it and goes straight to it"""
    out=[]
    for t in s.split():
        st=t[0]=='-';fx=t[0] in '-='
        p=tuple(map(int,t.lstrip('-=').split(',')))
        if not fx:p=snap(C,p)
        if not out:out=[p];keep=[0];continue
        out+= [p] if st else wire(C,out[-1],p)[1:]
        keep.append(len(out)-1)
    # simplify whole, but keep fixed ends
    r=list(LineString(out).simplify(tol).coords) if len(out)>2 else out
    r=[(round(x),round(y)) for x,y in r]
    return [p for i,p in enumerate(r) if i==0 or p!=r[i-1]]

import re,numpy as np
from PIL import Image,ImageDraw
from collections import deque
S=4;X0,Y0,X1,Y1=640,950,1190,1415
t=open('drawing.svg').read()
P=[]
for m in re.finditer(r'<path id="(wall-[^"]+)"[^>]*? d="([^"]+)"',t):
    if 'pit' in m[1]: continue
    pts=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
    if 'Z' in m[2]: pts.append(pts[0])
    P.append((m[1],pts))
def comps(half,skip=()):
    im=Image.new('L',((X1-X0)*S,(Y1-Y0)*S),0);d=ImageDraw.Draw(im);r=half*S
    for i,p in P:
        if i in skip: continue
        q=[((x-X0)*S,(y-Y0)*S) for x,y in p]
        d.line(q,fill=1,width=int(2*r))
        for x,y in q: d.ellipse((x-r,y-r,x+r,y+r),fill=1)
    a=np.array(im)
    names={'NW lobe':(768,1000),'SW end E-9':(700,1130),'west F-9':(770,1190),'south G-11':(895,1370),'NE G-8':(960,1050),'east I-9':(1140,1115),'gate H-10':(1056,1262),'yard well':(888,1112),'SE H-10':(950,1290)}
    lab={}
    for n,(x,y) in names.items():
        s=(int((y-Y0)*S),int((x-X0)*S))
        if n in lab: continue
        seen=np.zeros(a.shape,bool);dq=deque([s]);seen[s]=1
        while dq:
            r0,c0=dq.popleft()
            for dr,dc in((1,0),(-1,0),(0,1),(0,-1)):
                rr,cc=r0+dr,c0+dc
                if 0<=rr<a.shape[0] and 0<=cc<a.shape[1] and not seen[rr,cc] and not a[rr,cc]: seen[rr,cc]=1;dq.append((rr,cc))
        g=[k for k,(u,v) in names.items() if seen[int((v-Y0)*S),int((u-X0)*S)]]
        for k in g: lab[k]=tuple(g)
        lab.setdefault(n,(n,))
    return sorted(set(lab.values()))
for h in (0.5,1.5,2,2.5,3,3.5,4): print(h,comps(h))
print('--- plugs: which gap joins what, at half 1.5')
import itertools
base=list(P)
def seg_min(p,q):
    # min distance between two polylines and the points
    def pts(l):
        o=[]
        for a,b in zip(l,l[1:]):
            n=max(1,int(np.hypot(b[0]-a[0],b[1]-a[1])*2))
            o+= [(a[0]+(b[0]-a[0])*k/n,a[1]+(b[1]-a[1])*k/n) for k in range(n+1)]
        return np.array(o)
    A,B=pts(p),pts(q); D=np.hypot(A[:,None,0]-B[None,:,0],A[:,None,1]-B[None,:,1]); k=np.unravel_index(D.argmin(),D.shape)
    return D.min(),tuple(A[k[0]]),tuple(B[k[1]])
r=[]
inb=[(n,p) for n,p in base if any(X0<x<X1 and Y0<y<Y1 for x,y in p)]
for (n,p),(m,q) in itertools.combinations(inb,2):
    d,a,b=seg_min(p,q)
    if 1<d<9: r.append((d,n,m,a,b))
for x in sorted(r): print("%.1f %s %s %s %s"%x)

import re,math
s=open('drawing.svg').read()
P={}
for m in re.finditer(r'<path id="([^"]+)"[^>]*? d="([^"]+)"',s):
    if m[1].startswith(('wall','ledge')): P[m[1]]=[tuple(map(float,x.split(','))) for x in re.findall(r'[\d.]+,[\d.]+',m[2])]
segs=[(a,b) for k,p in P.items() if k.startswith('wall') for a,b in zip(p,p[1:])]
def dist(p,a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];L=dx*dx+dy*dy or 1
    t=max(0,min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/L));return math.hypot(p[0]-a[0]-t*dx,p[1]-a[1]-t*dy)
def cross(p,q,a,b):
    o=lambda u,v,w:(v[0]-u[0])*(w[1]-u[1])-(v[1]-u[1])*(w[0]-u[0])
    return o(p,q,a)*o(p,q,b)<0 and o(a,b,p)*o(a,b,q)<0
pts=[(8,26),(20,22),(33,21),(46,19),(59,19),(73,19),(86,20),(104,24)]; head=[(80,9.5),(76.5,30.5)]
for k,(cx,cy),r in (('ledge-1',(1306,426),range(91,150,3)),('ledge-2',(1062,1130),range(25,89,3)),('ledge-3',(1194,1062),range(10,80,3))):
    best=[]
    near=[g for g in segs if min(dist((cx,cy),*g),99)<98]
    L=P[k]; A=[(a[0]+(b[0]-a[0])*i/5,a[1]+(b[1]-a[1])*i/5) for a,b in zip(L,L[1:]) for i in range(5)]
    for ax,ay in {(round(a),round(b)) for a,b in A}:
        for th in r:
            for f in (1,-1):
                c,n=math.cos(math.radians(th)),math.sin(math.radians(th))
                T=lambda p:(ax+(p[0]-44)*c-(p[1]-21)*f*n, ay+(p[0]-44)*n+(p[1]-21)*f*c)
                q=[T(p) for p in pts]; h=[T(p) for p in head]
                if any(cross(u,v,*g) for u,v in zip(q,q[1:]) for g in near): continue
                d=min(dist(p,*g) for p in q+h for g in near)
                best.append((round(d,1),round(math.hypot(ax-cx,ay-cy),1),ax,ay,th,f,[round(x) for x in q[0]+q[-1]]))
    best.sort(key=lambda t:-(t[0]-t[1]*.15)); print(k); [print('  ',b) for b in best[:6]]

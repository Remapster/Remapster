import re,math
s=open('drawing.svg').read()
segs=[];led={}
for m in re.finditer(r'<path id="([^"]+)"[^>]*data-layer="walls"[^>]* d="([^"]+)"',s):
    n=[float(v) for v in re.findall(r'-?[\d.]+',m[2])] if 'H' not in m[2] and 'V' not in m[2] else []
    p=list(zip(n[::2],n[1::2]))
    if m[2].endswith('Z'): p.append(p[0])
    if m[1] in('ledge-1','ledge-2','ledge-3','ledge-4','ledge-5'): led[m[1]]=p
    else: segs+=list(zip(p,p[1:]))
def d(p,s):
    (a,b),(c,e)=s;vx,vy=c-a,e-b;L=vx*vx+vy*vy or 1
    t=max(0,min(1,((p[0]-a)*vx+(p[1]-b)*vy)/L));return math.hypot(p[0]-a-t*vx,p[1]-b-t*vy)
def X(p,q,s):
    a,b=s;o=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    return o(p,q,a)*o(p,q,b)<0 and o(a,b,p)*o(a,b,q)<0
S=[(8,26),(20.4,22.9),(33,20.7),(46,19.4),(59,18.8),(73,19.2),(86,20.4),(104,24)]
H=[(104,24),(80,9.5),(76.5,30.5)]
for k,g in (('ledge-1',-55),('ledge-2',-125),('ledge-3',-35),('ledge-4',145),('ledge-5',-120)):
    best=[];P=led[k]
    near=[q for q in segs if d(P[len(P)//2],q)<110]
    for (a,b),(c,e) in zip(P,P[1:]):
        for t in (0,.25,.5,.75):
            x=round(a+(c-a)*t);y=round(b+(e-b)*t)
            for r in range(g-40,g+41,2):
                co,si=math.cos(math.radians(r)),math.sin(math.radians(r))
                T=lambda p:(x+(p[0]-44)*co-(p[1]-21)*si,y+(p[0]-44)*si+(p[1]-21)*co)
                sh=list(map(T,S));hd=list(map(T,H))
                cr=sum(X(p,q,w) for w in near for p,q in zip(sh,sh[1:]))
                hc=min(d(p,w) for p in hd for w in near);sc=min(d(p,w) for p in sh[:-1] for w in near)
                best.append((-20*cr+min(hc,9)+2*min(sc,4.5),cr,round(hc,1),round(sc,1),x,y,r))
    print(k,P,sorted(best,reverse=True)[:3])

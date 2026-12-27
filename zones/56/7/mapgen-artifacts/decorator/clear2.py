import re,math
s=open('drawing.svg').read()
segs=[]
for m in re.finditer(r'<poly(line|gon) points="([^"]+)" id="([^"]+)"[^>]*data-layer="walls"',s):
    p=[tuple(map(float,q.split(','))) for q in m[2].split()]
    if m[1]=='gon': p.append(p[0])
    segs+=[(m[3],a,b) for a,b in zip(p,p[1:])]
shaft=[(8,26),(27,22),(44,20),(60,19),(76,19.5)]
head=[(104,24),(80,9.5),(83,19.5),(76.5,30.5)]
def d(p,a,b):
    vx,vy=b[0]-a[0],b[1]-a[1];L=vx*vx+vy*vy or 1
    t=max(0,min(1,((p[0]-a[0])*vx+(p[1]-a[1])*vy)/L))
    return math.hypot(p[0]-a[0]-t*vx,p[1]-a[1]-t*vy)
def dens(ps,n=12): return [(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for a,b in zip(ps,ps[1:]) for i in range(n+1)]
def ev(x,y,deg,k,edge):
    c,sn=math.cos(math.radians(deg)),math.sin(math.radians(deg))
    T=lambda p:(x+k*((p[0]-44)*c-(p[1]-21)*sn),y+k*((p[0]-44)*sn+(p[1]-21)*c))
    H=[T(p) for p in dens(head+head[:1])];S=[T(p) for p in dens(shaft)]
    h=min((d(p,a,b),i) for p in H for i,a,b in segs)
    t=min((d(p,a,b)-2.3*k,i) for p in S for i,a,b in segs if i!=edge)
    tail=min((d(S[0],a,b),i) for i,a,b in segs)
    return min(h[0],t[0],tail[0]),h,t,tail
segs=[q for q in segs if 740<min(q[1][0],q[2][0])<900 and 1140<max(q[1][1],q[2][1])<1345]
dens=lambda ps,n=5:[(a[0]+(b[0]-a[0])*i/n,a[1]+(b[1]-a[1])*i/n) for a,b in zip(ps,ps[1:]) for i in range(n+1)]
for name,edge,xs,ys,degs in [('NE','ledge-5',range(856,868),range(1203,1212),range(80,106,3)),('SW','ledge-7',range(782,799),range(1258,1280),range(45,80,3))]:
    es=[(a,b) for i,a,b in segs if i==edge]
    r=[(ev(x,y,g,.9,edge),x,y,g) for x in xs for y in ys if min(d((x,y),a,b) for a,b in es)<1.2 for g in degs]
    r.sort(key=lambda q:-q[0][0])
    for q in r[:5]: print(name,q[1:],[(round(z[0],1),z[1]) for z in q[0][1:]])

import math,re
def pts(d): return [tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',d)]
svg=open('drawing.svg').read()
L={m[0]:(pts(m[2]),'Z' in m[2]) for m in re.findall(r'<path id="((?:wall|ledge)-[^"]+)"()[^>]*? d="([^"]+)"',svg)}
segs=[(k,a,b) for k,(p,z) in L.items() for a,b in zip(p,p[1:]+([p[0]] if z else []))]
def dps(p,a,b):
    vx,vy=b[0]-a[0],b[1]-a[1];t=max(0,min(1,((p[0]-a[0])*vx+(p[1]-a[1])*vy)/((vx*vx+vy*vy) or 1)))
    return math.dist(p,(a[0]+t*vx,a[1]+t*vy))
def X(a,b,c,d):
    o=lambda p,q,r:(q[0]-p[0])*(r[1]-p[1])-(q[1]-p[1])*(r[0]-p[0])
    return o(a,b,c)*o(a,b,d)<0 and o(c,d,a)*o(c,d,b)<0
def place(x,y,deg,s):
    c,n=math.cos(math.radians(deg)),math.sin(math.radians(deg))
    f=lambda p:(x+s*((p[0]-44)*c-(p[1]-21)*n),y+s*((p[0]-44)*n+(p[1]-21)*c))
    H=[f(p) for p in [(104,24),(92,16.7),(80,9.5),(83,19.5),(76.5,30.5),(90,27.2)]]
    S=[f(p) for p in [(8,26),(27,21.7),(46.5,19.3),(66,19),(83,20)]]
    return H,S
def score(x,y,deg,s,ledge):
    H,S=place(x,y,deg,s); near=[g for g in segs if min(math.dist(g[1],(x,y)),math.dist(g[2],(x,y)))<110]
    hs=list(zip(H,H[1:]+H[:1])); 
    if any(X(p,q,a,b) for p,q in hs for k,a,b in near): return None
    cr=[k for p,q in zip(S,S[1:]) for k,a,b in near if X(p,q,a,b)]
    if cr!=[ledge]: return None
    head=min(min(dps(p,a,b) for p in H) for k,a,b in near)
    head=min(head,min(min(dps(a,p,q),dps(b,p,q)) for p,q in hs for k,a,b in near))
    tail=min(dps(S[0],a,b) for k,a,b in near)
    return head,tail
if __name__=='__main__':
    for led,box,dirs in [('ledge-t9f32e',(1000,1066,975,1025),range(-170,-9,5)),('ledge-t6baec',(1180,1246,1025,1065),range(5,176,5)),('ledge-1',(985,1035,790,812),range(150,211,5)),('ledge-2',(1300,1345,915,942),range(150,211,5))]:
        for s in (.65,1):
            r=[]
            for x in range(box[0],box[1]):
                for y in range(box[2],box[3]):
                    for d in dirs:
                        q=score(x,y,d,s,led)
                        if q: r.append((round(min(q),1),round(q[0],1),round(q[1],1),x,y,d))
            print(led,s,len(r),sorted(r,reverse=True)[:6])

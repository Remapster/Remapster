import re,math
s=open('drawing.svg').read()
segs=[];led={}
want={'ledge-1','ledge-2','ledge-3','ledge-4','ledge-5','ledge-13','ledge-14'}
def pts(d):
    out=[];cx=cy=0;start=None;sub=[]
    for c,a in re.findall(r'([MLHVZ])([^MLHVZ]*)',d):
        n=[float(v) for v in re.findall(r'-?[\d.]+',a)]
        if c=='M':
            if sub: out.append(sub)
            sub=[];c='L'
        if c=='L':
            for x,y in zip(n[::2],n[1::2]): sub.append((x,y))
        elif c=='H':
            for x in n: sub.append((x,sub[-1][1]))
        elif c=='V':
            for y in n: sub.append((sub[-1][0],y))
        elif c=='Z': sub.append(sub[0])
    out.append(sub);return out
for m in re.finditer(r'<path [^>]*>',s):
    t=m[0]
    if not re.search(r'data-layer="walls',t): continue
    i=re.search(r' id="([^"]+)"',t)[1]; d=re.search(r' d="([^"]+)"',t)[1]
    assert not re.search('[a-zCQSTA]',d),i
    for p in pts(d):
        if i in want: led[i]=p
        else: segs+=list(zip(p,p[1:]))
def d(p,s):
    (a,b),(c,e)=s;vx,vy=c-a,e-b;L=vx*vx+vy*vy or 1
    t=max(0,min(1,((p[0]-a)*vx+(p[1]-b)*vy)/L));return math.hypot(p[0]-a-t*vx,p[1]-b-t*vy)
def X(p,q,s):
    a,b=s;o=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    return o(p,q,a)*o(p,q,b)<0 and o(a,b,p)*o(a,b,q)<0
OUT=[(27.7,19.6),(40.6,19.2),(53.5,19.6),(57,20),(54,11.4),(78,25.9),(50.5,32.4),(56,23.8),(47.1,23.1),(27.7,22.2),(27.7,19.6)]
def ev(k,x,y,r,K):
    co,si=math.cos(math.radians(r)),math.sin(math.radians(r))
    T=lambda p:(x+K*((p[0]-44)*co-(p[1]-21)*si),y+K*((p[0]-44)*si+(p[1]-21)*co))
    o=[T(p) for p in OUT];P=led[k]
    w=[q for q in segs if d((x,y),q)<60]
    if any(X(p,q,z) for z in w for p,q in zip(o,o[1:])): c=-1
    else: c=min(min(d(p,z) for p in o for z in w),min(d(e,(p,q)) for z in w for e in z for p,q in zip(o,o[1:])))-1.5
    # samples of the ledge under/near the shape; axis crossing
    A,B=T((27.7,20.9)),T((78,25.9));L=sum(math.dist(a,b) for a,b in zip(P,P[1:]));acc=0;t=loc=None
    a0,b0=T((27.7,20.9)),T((60,22.4))
    for a,b in zip(P,P[1:]):
        for (p,q),off in (((a0,b0),0),((b0,B),32.3)):
            if X(p,q,(a,b)):
                den=(q[0]-p[0])*(b[1]-a[1])-(q[1]-p[1])*(b[0]-a[0])
                u=((a[0]-p[0])*(b[1]-a[1])-(a[1]-p[1])*(b[0]-a[0]))/den
                h=(p[0]+u*(q[0]-p[0]),p[1]+u*(q[1]-p[1]))
                t=(acc+math.dist(a,h))/L;loc=off+u*(32.3 if off==0 else 18)
        acc+=math.dist(a,b)
    return round(c,2),t and round(t,2),loc and round(loc,1),round(L,1)
if __name__=='__main__':
    cur={1:('ledge-1',815,1180,-57,.5),2:('ledge-2',1298.89,858.8,-110,.5),3:('ledge-3',1446,913,-20,.5),4:('ledge-4',1241.98,1260.75,162,.5),5:('ledge-5',1426.86,1499.74,-112,.5),6:('ledge-13',1564,928,0,.3),7:('ledge-14',1699,992,180,.3)}
    for i,v in cur.items():
        print(i,v,led[v[0]],'full',ev(*v[:4],1),'small',ev(*v))

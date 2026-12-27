import re,math
src=open('scratch/fit.py').read().split("S=[(8,26)")[0]; exec(src)
OUT=[(7.7,24.7),(20.4,21.3),(33.3,18.8),(46.3,17.1),(59.5,16.5),(72.9,16.9),(82,17.7),(80,9.5),(104,24),(76.5,30.5),(82,22.3),(72.6,21.5),(59.6,21.1),(46.7,21.6),(33.8,22.7),(21.1,24.5),(8.3,27.3),(7.7,24.7)]
MID=[(8,26),(20.4,22.9),(33,20.7),(46,19.4),(59,18.8),(73,19.2),(86,20.4),(104,24)]
def ev(k,x,y,r):
    co,si=math.cos(math.radians(r)),math.sin(math.radians(r))
    T=lambda p:(x+(p[0]-44)*co-(p[1]-21)*si,y+(p[0]-44)*si+(p[1]-21)*co)
    o=list(map(T,OUT));m=list(map(T,MID));w=near[k]
    if any(X(p,q,s) for s in w for p,q in zip(o,o[1:])): c=-1
    else: c=min(min(d(p,s) for p in o for s in w),min(d(e,(p,q)) for s in w for e in s for p,q in zip(o,o[1:])))-1.5
    # where along the ledge it crosses, 0..1, and how far along the arrow
    P=led[k];L=[math.dist(a,b) for a,b in zip(P,P[1:])];t=None
    for i,(a,b) in enumerate(zip(P,P[1:])):
        for j,(p,q) in enumerate(zip(m,m[1:])):
            if X(p,q,(a,b)): t=((sum(L[:i])+L[i]/2)/sum(L));loc=j
    if t is None: return (-9,0,0)
    return (c,t,loc)
near={k:[q for q in segs if d(P[len(P)//2],q)<110] for k,P in led.items()}
cur={'ledge-1':(815,1180,-57),'ledge-2':(1295,864,-115),'ledge-3':(1440,911,-27),'ledge-4':(1248,1265,155),'ledge-5':(1424,1503,-114)}
sug={'ledge-2':(1297,858,-109),'ledge-3':(1446,913,-21),'ledge-4':(1244,1261,164),'ledge-5':(1432,1503,-99)}
for k in cur:
    print(k,'now',ev(k,*cur[k]))
    if k not in sug: continue
    X0,Y0,R0=sug[k];print('  suggested',sug[k],ev(k,*sug[k]))
    b=[]
    for x in range(X0-8,X0+9):
        for y in range(Y0-8,Y0+9):
            for r in range(R0-14,R0+15):
                c,t,l=ev(k,x,y,r)
                if c>0 and .25<=t<=.75 and 1<=l<=4: b.append((round(c,2),round(t,2),l,x,y,r))
    print('  best',sorted(b,reverse=True)[:3])

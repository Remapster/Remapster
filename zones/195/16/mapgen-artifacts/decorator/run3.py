import sys;sys.path.insert(0,'scratch')
from fit3 import *
HEAD=[(78,25.9),(66,18.6),(54,11.4),(56.5,18),(57,21.4),(54,26.5),(50.5,32.4),(64,29.1)]
def head(k,x,y,r,K):
    co,si=math.cos(math.radians(r)),math.sin(math.radians(r))
    P=led[k]
    return round(min(d((x+K*((p[0]-44)*co-(p[1]-21)*si),y+K*((p[0]-44)*si+(p[1]-21)*co)),q) for p in HEAD for q in zip(P,P[1:]))-1.5,2)
cur=[(1,'ledge-1',815,1180,-57,.5),(2,'ledge-2',1298.89,858.8,-110,.5),(3,'ledge-3',1446,913,-20,.5),(4,'ledge-4',1241.98,1260.75,162,.5),(5,'ledge-5',1426.86,1499.74,-112,.5),(6,'ledge-13',1564,928,0,.3),(7,'ledge-14',1699,992,180,.3)]
for i,k,x0,y0,r0,K in cur:
    b=[]
    R=3 if K==.5 else 1.2; st=.5 if K==.5 else .2
    n=int(R/st)
    for a in range(-n,n+1):
        for c_ in range(-n,n+1):
            for r in range(r0-8,r0+9,1 if K<.4 else 2):
                x,y=round(x0+a*st,2),round(y0+c_*st,2)
                c,t,l,L=ev(k,x,y,r,K)
                if c<=0 or t is None or not .3<=t<=.7: continue
                h=head(k,x,y,r,K)
                mv=math.hypot(x-x0,y-y0)
                b.append((round(min(c,4)+1.0*min(h,2.5)-.25*mv-.04*abs(r-r0),2),c,h,t,l,x,y,r))
    print(i,'as is',ev(k,x0,y0,r0,K),head(k,x0,y0,r0,K)); print('  ',*sorted(b,reverse=True)[:3],sep='\n   ')

import math,sys
sys.path.insert(0,'scratch')
from fit import *
TE,ON=4.5,6
def go(name,led,xs,ys,ks,As,near):
    l=L[led+'#0']; W=[(i,w) for i,w in L.items() if min(math.hypot(x-near[0],y-near[1]) for x,y in w)<60]; out=[]
    for X in xs:
     for Y in ys:
      for K in ks:
       for A in As:
        c,s=math.cos(math.radians(A)),math.sin(math.radians(A))
        f=lambda p:(X+K*((p[0]-44)*c-(p[1]-21)*s),Y+K*((p[0]-44)*s+(p[1]-21)*c))
        m=lambda pts,w:min(sd(p,a,b) for p in pts for a,b in zip(w,w[1:]))
        H=[f(p) for p in dens(head)];T=[f(p) for p in dens(tail)]
        hl=m(H,l)-4*K-1.5
        hw=min(m(H+T,w) for i,w in W if i!=led+'#0')-4*K-1.5
        te=m([f((27.7,21))],l); on=m([(X,Y)],l)
        if te>=TE and on<ON: out.append((round(min(hl,hw),1),X,Y,K,A,'ledge %.1f wall %.1f tailbehind %.1f anchor-off %.1f'%(hl,hw,te,on)))
    print(name);[print(o) for o in sorted(out,reverse=True)[:8]]
    for k in ks:
        b=[o for o in out if o[3]==k]; print(k,max(b) if b else None)
go('687','ledge-td82e5',range(1179,1186),range(1243,1253),(.5,.55,.6,.65),range(-110,-79,5),(1182,1247))

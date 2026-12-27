import math,random,re,sys
# even out the fan: one side by hill climbing on the places of the line ends along the walls, whole px
def at(pts,t):
    for a,b in zip(pts,pts[1:]):
        s=math.dist(a,b)
        if t<=s+1e-9: return (a[0]+(b[0]-a[0])*t/s,a[1]+(b[1]-a[1])*t/s)
        t-=s
    return pts[-1]
def ln(p): return sum(math.dist(a,b) for a,b in zip(p,p[1:]))
def pd(p,a,b):
    t=max(0,min(1,((p[0]-a[0])*(b[0]-a[0])+(p[1]-a[1])*(b[1]-a[1]))/math.dist(a,b)**2))
    return math.dist(p,(a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
def gaps(p,q):
    i=min(pd(p[0],*q),pd(q[0],*p)); m=pd(((p[0][0]+p[1][0])/2,(p[0][1]+p[1][1])/2),*q)
    o=min(pd(p[1],*q),pd(q[1],*p)); return i,m,o
def side(I,O,n,seed):
    R=random.Random(seed); LI,LO=ln(I),ln(O)
    a=[LI*k/n for k in range(n+1)]; b=[LO*k/n for k in range(n+1)]
    r=lambda p:(round(p[0]),round(p[1]))
    line=lambda k:(r(at(I,a[k])),r(at(O,b[k])))
    L=[line(k) for k in range(n+1)]
    def c(k):
        i,m,o=gaps(L[k],L[k+1])
        return 8*max(0,4.2-i)**2+20*max(0,m-6.4)**2+.3*(i-4.4)**2+.5*(m-6)**2+.1*(o-7.8)**2+(50 if m>6.5 else 0)
    C=[c(k) for k in range(n)]; T=6.
    for it in range(120000):
        T=3*(1-it/120000)**2+1e-3
        k=R.randrange(1,n); oa,ob,oL=a[k],b[k],L[k]
        a[k]=min(max(a[k]+R.gauss(0,1),a[k-1]+1),a[k+1]-1) ; b[k]=min(max(b[k]+R.gauss(0,1.5),b[k-1]+1),b[k+1]-1)
        L[k]=line(k); n1,n2=c(k-1),c(k); d=n1+n2-C[k-1]-C[k]
        if d<0 or R.random()<math.exp(-d/T): C[k-1],C[k]=n1,n2
        else: a[k],b[k],L[k]=oa,ob,oL
    return sum(C),L
IW=[(1043,1218),(1043,1248),(1052,1259),(1086,1259)]; OW=[(1005,1218),(1005,1270),(1030,1300),(1086,1300)]
IE=[(1090,1259),(1124,1259),(1133,1248),(1133,1218)]; OE=[(1090,1300),(1143,1300),(1171,1275),(1171,1218)]
n=int(sys.argv[1]); S=[]
for I,O in((IW,OW),(IE,OE)): cst,L=min(side(I,O,n,s) for s in range(4)); S+=L; print('cost',round(cst,1))
G=[gaps(p,q) for p,q in zip(S,S[1:])]
for j,nm in enumerate(('inner','middle','outer')): print(nm,' '.join('%.1f'%g[j] for g in G))
els='\n'.join('<path id="stairs-ramp-%d" class="rm-s-stair" data-layer="stairs" d="M%d,%d L%d,%d"/>'%((i+1,)+p+q) for i,(p,q) in enumerate(S))
f='out/decor.svg'; s=open(f).read(); s=re.sub(r'<path id="stairs-ramp-[^>]*/>\n','',s)
open(f,'w').write(s.replace('data-name="Halls and ramp">\n','data-name="Halls and ramp">\n'+els+'\n'))

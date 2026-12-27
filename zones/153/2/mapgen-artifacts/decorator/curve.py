import re, numpy as np
from shapely.geometry import Polygon, LineString, Point
s=open('drawing.svg').read(); dec=open('out/decor.svg').read()
old=__import__('subprocess').run(['git','show','HEAD:./out/decor.svg'],capture_output=True,text=True).stdout or dec
P=lambda d:[tuple(map(int,p.split(','))) for p in re.findall(r'-?\d+,-?\d+',d)]
src={n:P(re.search(r'id="shore\.%s"[^>]* d="([^"]+)"'%n,open('scratch/r0.svg').read()).group(1)) for n in 'northwest southwest southeast northeast island'.split()}
fl={n:Polygon(P(re.search(r'id="%s"[^>]* d="([^"Z]+)'%i,s).group(1))).buffer(0) for n,i in dict(northwest='floor-1',northeast='floor-2',southwest='floor-3',southeast='floor-5',island='floor-4').items()}
wall=P(re.search(r'id="wall-t647f6"[^>]* d="([^"]+)"',s).group(1))[::-1]
def bez(p,closed):
    n=len(p);p=np.array(p,float);out=[]
    for i in range(n if closed else n-1):
        a,b=p[i],p[(i+1)%n]
        q=p[(i-1)%n] if closed or i else a; r=p[(i+2)%n] if closed or i+2<n else b
        L=np.linalg.norm(b-a)
        def tan(u,v,w):  # unit tangent at v, chord lengths weighted
            d1,d2=np.linalg.norm(v-u),np.linalg.norm(w-v)
            if d1==0 or d2==0: return (w-u)/np.linalg.norm(w-u)
            t=(v-u)/d1*d2+(w-v)/d2*d1; return t/np.linalg.norm(t)
        out.append((a,a+tan(q,a,b)*L*.33,b-tan(a,b,r)*L*.33,b))
    return out
def samp(bs):
    t=np.linspace(0,1,13)[:,None]
    return np.vstack([(1-t)**3*a+3*(1-t)**2*t*c+3*(1-t)*t*t*d+t**3*b for a,c,d,b in bs])
f=lambda q:'%g,%g'%(round(q[0],1),round(q[1],1))
def cmd(bs): return ' '.join('C%s %s %s'%(f(c),f(d),f(b)) for a,c,d,b in bs)
res={}
for n,p in src.items():
    cl=n=='island'
    ring=p+[p[0]] if cl else p
    q=list(LineString(ring).simplify(1.0).coords)
    qq=[]
    for a,b in zip(q,q[1:]):
        L=np.hypot(b[0]-a[0],b[1]-a[1]); k=int(L//24)+1
        qq+=[(a[0]+(b[0]-a[0])*t/k,a[1]+(b[1]-a[1])*t/k) for t in range(k)]
    q=qq+[q[-1]]
    if cl:q=q[:-1]
    base=[np.array(v) for v in q]; amt=[0. if (not cl and i in(0,len(q)-1)) else 0. for i in range(len(q))]
    F=fl[n]
    def norm(i):
        N=len(base);u=base[(i-1)%N] if cl or i else base[i];w=base[(i+1)%N] if cl or i<N-1 else base[i]
        t=(w-u)/np.linalg.norm(w-u);v=np.array([-t[1],t[0]])
        return v if not F.contains(Point(base[i]+v*1.5)) else -v
    for it in range(20):
        pts=[np.round(base[i]+norm(i)*amt[i]) for i in range(len(base))]
        bs=bez(pts,cl); bad=False
        for i,b in enumerate(bs):
            m=max([F.exterior.distance(Point(x)) for x in samp([b]) if F.contains(Point(x))]+[0])
            if m>1.0:
                bad=True
                for j in(i,(i+1)%len(amt)):
                    if cl or 0<j<len(amt)-1: amt[j]=min(amt[j]+.5,2)
        if not bad:break
    S=samp(bs)
    inn=max([F.exterior.distance(Point(x)) for x in S if F.contains(Point(x))]+[0]); outd=max(F.distance(Point(x)) for x in S)
    print(n,len(p),'->',len(pts),'max into floor %.1f, max off floor %.1f'%(inn,outd))
    res[n]=(pts[0],bs)
full='M'+f(res['northwest'][0])+' '+cmd(res['northwest'][1])+' L750,1041 '+cmd(res['southwest'][1])
i,j=wall.index((1010,1293)),wall.index((1126,1400))
full+=' L'+' L'.join(map(f,wall[i+1:j+1]))+' '+cmd(res['southeast'][1])+' L1299,1015 '+cmd(res['northeast'][1])+' Z M'+f(res['island'][0])+' '+cmd(res['island'][1])+' Z'
def put(i,d):
    global dec
    dec,k=re.subn(r'(id="%s"[^>]* d=")[^"]+'%re.escape(i),lambda m:m.group(1)+d,dec); assert k==1
put('water.pond',full)
for n,(a,bs) in res.items(): put('shore.'+n,'M'+f(a)+' '+cmd(bs)+(' Z' if n=='island' else ''))
open('out/decor.svg','w').write(dec)

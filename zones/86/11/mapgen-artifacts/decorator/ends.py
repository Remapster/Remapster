import re,math,sys
W=[]
for d in re.findall(r'<path id="(?:wall|ledge)-[^"]*"[^>]* d="([^"]*)"',open('drawing.svg').read()):
    p=[tuple(map(float,x.split(','))) for x in re.findall(r'[-\d.]+,[-\d.]+',d)]
    if d.strip().endswith('Z'): p.append(p[0])
    W+=list(zip(p,p[1:]))
def dist(q):
    b=9e9
    for (a,c) in W:
        dx,dy=c[0]-a[0],c[1]-a[1]; L=dx*dx+dy*dy
        t=max(0,min(1,((q[0]-a[0])*dx+(q[1]-a[1])*dy)/L)) if L else 0
        b=min(b,math.hypot(q[0]-a[0]-t*dx,q[1]-a[1]-t*dy))
    return b
def corners(q,u):  # butt end, 1.5 px wide
    return max(dist((q[0]-u[1]*k,q[1]+u[0]*k)) for k in(-.75,0,.75))
def ray(q,u):
    best=None
    for a,c in W:
        ex,ey=c[0]-a[0],c[1]-a[1]; D=u[0]*ey-u[1]*ex
        if abs(D)<1e-9: continue
        wx,wy=a[0]-q[0],a[1]-q[1]
        t=(wx*ey-wy*ex)/D; s=(wx*u[1]-wy*u[0])/D
        if 0<=s<=1 and -3<t<8 and (best is None or abs(t)<abs(best)): best=t
    return best
s=open('out/decor.svg').read(); ch=[]
def fix(m):
    i=m[1]; p=[tuple(map(float,x.split(','))) for x in re.findall(r'[-\d.]+,[-\d.]+',m[3])]; o=list(p)
    for e,n in((0,1),(-1,-2)):
        q=p[e]; u=(q[0]-o[n][0],q[1]-o[n][1]); L=math.hypot(*u); u=(u[0]/L,u[1]/L)
        t=ray(q,u); c=corners(q,u); new=q
        if c>1.4 and t is not None and t>0:
            # whole px near the wall's middle, least bend, corners inside the ink
            C=[]
            for x in range(int(q[0])-5,int(q[0])+6):
                for y in range(int(q[1])-5,int(q[1])+6):
                    v=(x-q[0],y-q[1]); al=v[0]*u[0]+v[1]*u[1]; of=abs(v[0]*u[1]-v[1]*u[0])
                    if 0<al<=t+1.2 and of<=.8:
                        w=(x-o[n][0],y-o[n][1]); l=math.hypot(*w); k=corners((x,y),(w[0]/l,w[1]/l))
                        C.append((k>1.3,of+.5*k,x,y,k))
            if C: b=min(C); new=(b[2],b[3])
            p[e]=new
        print(i,'start' if e==0 else 'end',q,'gap(ink) %.1f'%(dist(q)-1.5),'worst corner %.1f'%(c-1.5),'ray',t and round(t,1),'->',new if new!=q else '-','%.1f'%(corners(new,u)-1.5))
    if p!=o: ch.append(i)
    return m[1].join(['<path id="','"'])+m[2]+' d="M'+' L'.join('%g,%g'%x for x in p)+'"'
s=re.sub(r'<path id="(stairs\.[^"]*)"([^>]*) d="([^"]*)"',fix,s)
s=re.sub(r'<use id="oneway\.[^>]*/>\n','',s)
print(len(ch),ch)
if '-w' in sys.argv: open('out/decor.svg','w').write(s)

# ends of the stair lines against the wall ink of the composed map (preview/map.svg, units of 4 px)
import re,math,sys
M=open('preview/map.svg').read(); P=[]
for tag in re.findall(r'<path [^>]*>',M):
    if re.search(r' id="(wall-|ledge-)',tag) and 'rm-f-ink' in tag:
        d=re.search(r' d="([^"]*)"',tag)[1]
        assert not re.search(r'[a-zCSQAHVT]',d.replace('Z','')),d[:80]
        subs=[[(4*float(a),4*float(b)) for a,b in re.findall(r'([-\d.]+),([-\d.]+)',x)] for x in d.split('M') if x.strip()]
        P.append(subs)
def depth(q):
    """px inside the ink (+) or away from it (-)"""
    best=-9e9
    for subs in P:
        ins=False; dm=9e9
        for r in subs:
            for (ax,ay),(bx,by) in zip(r,r[1:]+r[:1]):
                if (ay>q[1])!=(by>q[1]) and q[0]<ax+(q[1]-ay)*(bx-ax)/(by-ay): ins=not ins
                dx,dy=bx-ax,by-ay; L=dx*dx+dy*dy
                t=max(0,min(1,((q[0]-ax)*dx+(q[1]-ay)*dy)/L)) if L else 0
                dm=min(dm,math.hypot(q[0]-ax-t*dx,q[1]-ay-t*dy))
        best=max(best,dm if ins else -dm)
    return best
def end(q,o):
    u=(q[0]-o[0],q[1]-o[1]); L=math.hypot(*u); u=(u[0]/L,u[1]/L)
    return min(depth((q[0]-u[1]*k,q[1]+u[0]*k)) for k in(-.75,0,.75))
src=sys.argv[1]; s=open(src).read(); ch=[]
def fix(m):
    p=[tuple(map(float,x.split(','))) for x in m[3].replace('M','').replace('L','').split()]; o=list(p)
    for e,n in((0,1),(-1,-2)):
        q=p[e]; k0=end(q,o[n]); new=q
        if k0<.15:
            u=(q[0]-o[n][0],q[1]-o[n][1]); L=math.hypot(*u); u=(u[0]/L,u[1]/L); C=[]
            for dx in range(-5,6):
                for dy in range(-5,6):
                    al=dx*u[0]+dy*u[1]; of=abs(dx*u[1]-dy*u[0]); r=(q[0]+dx,q[1]+dy)
                    if -2.5<=al<=4.5 and of<=1:
                        k=end(r,o[n])
                        if k>=.15: C.append((of-.8*min(k,.8),r,k))
            if C: new=min(C)[1]
            else: print('NO FIT',m[1],q)
        p[e]=new
        print(m[1],'start' if e==0 else 'end','%g,%g %.2f'%(*q,k0),'-> %g,%g %.2f'%(*new,end(new,o[n])) if new!=q else 'kept')
    if p!=o: ch.append(m[1])
    return f'<path id="{m[1]}"{m[2]} d="M'+' L'.join('%g,%g'%x for x in p)+'"'
s=re.sub(r'<path id="(stairs\.[^"]*)"([^>]*) d="([^"]*)"',fix,s)
s=re.sub(r'<use id="oneway\.[^>]*/>\n','',s)
print(len(ch),ch)
if '-w' in sys.argv: open('out/decor.svg','w').write(s)

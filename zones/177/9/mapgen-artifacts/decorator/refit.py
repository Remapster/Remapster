import re,math
def poly(i):
    d=re.search(r'id="%s"[^>]* d="([^"]*)"'%i,open('drawing.svg').read()).group(1)
    assert 'C' not in d and 'Q' not in d,d
    return [tuple(map(float,p)) for p in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',d)]
W1,W17=poly('wall-1'),poly('wall-17')
def hit(a,b,W):  # line through a,b; crossing nearest a
    best=None;dx,dy=b[0]-a[0],b[1]-a[1]
    for p,q in zip(W,W[1:]):
        ex,ey=q[0]-p[0],q[1]-p[1];den=dx*ey-dy*ex
        if abs(den)<1e-9: continue
        t=((p[0]-a[0])*ey-(p[1]-a[1])*ex)/den
        u=((p[0]-a[0])*dy-(p[1]-a[1])*dx)/den
        if -1e-6<=u<=1+1e-6 and (best is None or abs(t)<abs(best)): best=t
    assert best is not None,(a,b)
    r=(round(a[0]+best*dx),round(a[1]+best*dy))
    assert math.dist(r,a)<9,(a,r)
    return r
s=open('out/decor.svg').read()
m=re.search(r'(<path id="stairs-south"[^>]* d=")([^"]*)',s)
out=[]
for a,b,c,d in re.findall(r'M(\d+),(\d+) L(\d+),(\d+)',m[2]):
    P,Q=(int(a),int(b)),(int(c),int(d))
    near=lambda p,W:min(math.dist(p,((x0+(x1-x0)*k/20),(y0+(y1-y0)*k/20))) for (x0,y0),(x1,y1) in zip(W,W[1:]) for k in range(21))
    A,B=(W17,W1) if near(P,W17)<near(P,W1) else (W1,W17)
    p,q=hit(P,Q,A),hit(Q,P,B); out.append("M%d,%d L%d,%d"%(*p,*q))
print(len(out)); 
open('out/decor.svg','w').write(s[:m.start(2)]+" ".join(out)+s[m.end(2):])

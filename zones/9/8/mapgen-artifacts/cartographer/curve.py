import re,math,sys
p='out/drawing.svg'; s=open(p).read()
C=(1024,1024)
def f(m):
    x0,y0,x1,y1=map(float,m.groups())
    a0=math.atan2(y0-C[1],x0-C[0]); a1=math.atan2(y1-C[1],x1-C[0])
    d=(a1-a0+math.pi)%(2*math.pi)-math.pi
    assert d>0
    # apex on r 58; two cubics, every point on whole px
    out=[];r=58
    k=4/3*math.tan(d/4)*r
    c1=(x0-k*math.sin(a0),y0+k*math.cos(a0)); c2=(x1+k*math.sin(a1),y1-k*math.cos(a1))
    q=lambda c:f'{round(c[0])},{round(c[1])}'
    P=[(x0,y0),tuple(map(round,c1)),tuple(map(round,c2)),(x1,y1)]
    dev=[]
    for i in range(101):
        t=i/100;b=[(1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3]
        dev.append(math.hypot(sum(w*z[0] for w,z in zip(b,P))-1024,sum(w*z[1] for w,z in zip(b,P))-1024))
    print(m[0],min(dev),max(dev),file=sys.stderr)
    return f'{x0:g},{y0:g} C{q(c1)} {q(c2)} {x1:g},{y1:g}'
s=re.sub(r'(\d+),(\d+) A58,58 0 0 1 (\d+),(\d+)',f,s)
s=s.replace('id="floor-2" class="rm-f-floor_built" data-layer="context"','id="floor-2" class="rm-f-floor_built" data-layer="context" data-covered="no"')
open(p,'w').write(s)

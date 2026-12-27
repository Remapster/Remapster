# arcs -> cubic curves of at most 60 degrees, whole-px end points kept
import re,math
p='out/drawing.svg'; s=open(p).read()
C=[(960,832),(1152,768),(1088,1088)]
def f(m):
    x0,y0=map(float,m.group(1).split(',')); lg,sw=int(m.group(2)),int(m.group(3)); x1,y1=map(float,m.group(4).split(','))
    cx,cy=min(C,key=lambda c:abs(math.hypot(x0-c[0],y0-c[1])-55)+abs(math.hypot(x1-c[0],y1-c[1])-55))
    a,b=math.atan2(y0-cy,x0-cx),math.atan2(y1-cy,x1-cx)
    d=(b-a)%(2*math.pi) if sw else -((a-b)%(2*math.pi))
    n=math.ceil(abs(d)/math.radians(60)); st=d/n; k=4/3*math.tan(st/4)*55; out=m.group(1); r=lambda v:f'{v:.1f}'.replace('.0','')
    for i in range(n):
        u,v=a+i*st,a+(i+1)*st
        e=(x1,y1) if i==n-1 else (round(cx+55*math.cos(v)),round(cy+55*math.sin(v)))
        out+=f' C{r(cx+55*math.cos(u)-k*math.sin(u))},{r(cy+55*math.sin(u)+k*math.cos(u))} {r(cx+55*math.cos(v)+k*math.sin(v))},{r(cy+55*math.sin(v)-k*math.cos(v))} {int(e[0])},{int(e[1])}'
    return out
s=re.sub(r'(\d+,\d+) A55,55 0 (\d) (\d) (\d+,\d+)',f,s)
open(p,'w').write(s)

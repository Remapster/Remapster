import re,math,sys
sys.path.insert(0,'.')
from svgedit import arc_centre
s=open('out/drawing.svg').read()
r=float(sys.argv[1])
# the way past the cut: inner side just outside the well's line, end short of the ledge
o=lambda a,q:(round(832+q*math.cos(math.radians(a))),round(1216+q*math.sin(math.radians(a))))
a,b=o(100,56),o(112,r)
c,d=o(180,56),o(180,r)
new=f'M{c[0]},{c[1]} A56,56 0 0 0 {a[0]},{a[1]} L{b[0]},{b[1]} A{r:g},{r:g} 0 0 1 {d[0]},{d[1]} Z'
s=re.sub(r'(id="floor-3" [^>]*?)( d=")[^"]*"',lambda m:m[1]+' data-covered="no"'+m[2]+new+'"',s)
def cub(d):
    out=[];p=(0,0)
    for c,a in re.findall(r'([MLAQZ])([^MLAQZ]*)',d):
        n=[float(x) for x in re.findall(r'-?[\d.]+',a)]
        if c!='A': out.append(c+a.strip()); p=tuple(n[-2:]) if n else p; continue
        e=tuple(n[5:]); cx,cy,rx,ry,_,t0,tu=arc_centre(p,('A',n[0],n[1],n[2],int(n[3]),int(n[4])),e)
        k=max(1,math.ceil(abs(tu)/(math.pi/(4 if rx>30 else 2))-1e-6)); h=tu/k; q=4/3*math.tan(h/4)
        for i in range(k):
            u=t0+i*h;v=u+h
            P=lambda t:(cx+rx*math.cos(t),cy+rx*math.sin(t)); D=lambda t:(-rx*math.sin(t),rx*math.cos(t))
            A,B=P(u),P(v); z=e if i==k-1 else B
            pts=[(A[0]+q*D(u)[0],A[1]+q*D(u)[1]),(B[0]-q*D(v)[0],B[1]-q*D(v)[1]),z]
            out.append('C'+' '.join((f'{round(x)},{round(y)}' if j==2 else f'{x:.1f},{y:.1f}') for j,(x,y) in enumerate(pts)))
        p=e
    return ' '.join(out)
s=re.sub(r' d="([^"]*)"',lambda m:' d="'+cub(m[1])+'"',s)
open('out/drawing.svg','w').write(s)

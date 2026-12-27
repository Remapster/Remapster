import re,subprocess
s=open('scratch/pond.py').read()
old=open('scratch/pond.py').read()
helper='''
def lines(k): return unary_union([LineString(s) for m in re.finditer(r'<path id="%s-[^"]*"[^>]* d="([^"]+)"'%k,D) for s in subs(m[1])])
WL,LG=lines('wall'),lines('ledge')
from shapely.geometry import Point
from shapely.ops import nearest_points
def snap(g):
    c=list(g.coords)
    for i in (0,-1):
        p=Point(c[i]); q=nearest_points(W,p)[0]
        if .5<p.distance(q)<11: c.insert(0,(q.x,q.y)) if i==0 else c.append((q.x,q.y))
    return c
def curve(c):
    c=[(round(x),round(y)) for x,y in c]
    if len(c)<3: return fmt(c)
    o='M%d,%d'%c[0]
    for i in range(1,len(c)-1):
        e=c[i+1] if i==len(c)-2 else ((c[i][0]+c[i+1][0])/2,(c[i][1]+c[i+1][1])/2)
        o+=' Q%d,%d %g,%g'%(*c[i],*e)
    return o
T0={}
for n,b in (('west','440 570 710 790'),('south','870 960 1095 1220')):
    t=subprocess.run(['./mgpy','measure.py','water',*b.split(),'--minus-floor'],capture_output=True,text=True).stdout
    T0[n]=re.search(r'd="([^"]+)"',t)[1]
'''
s=s.replace("def fmt(",'\n__F__def fmt(',1)
a,b=s.split('__F__'); line,rest=b.split('\n',1)
s=a+line+helper+rest
# drop the old edge paths before writing new ones
s=s.replace("O=open('out/decor.svg').read()","O=re.sub(r'<path id=\"edge[.][^>]*/>\\n?','',open('out/decor.svg').read())")
s=s.replace('r in [fill','r in [fill')
open('scratch/pond.py','w').write(s)

import re
f='out/drawing.svg'; s=open(f).read()
from shapely.geometry import LineString,Point
def d(i): return re.search(r'<path id="%s" [^>]*? d="([^"]*)"'%re.escape(i),s).group(1)
def pts(t): return [tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',t)]
def rm(i):
    global s; s,n=re.subn(r'<path id="%s" [^>]*/>\n?'%re.escape(i),'',s); assert n==1,i
def put(i,t):
    global s; o=d(i); m=re.search(r'<path id="%s" [^>]*>'%re.escape(i),s); s=s[:m.start()]+m.group(0).replace(f'd="{o}"',f'd="{t}"')+s[m.end():]
rm('ledge-47.1'); put('ledge-47.2','M969.7,990 L973,979 L976,977')
rm('ledge-48.1'); put('ledge-48.2','M1046,907 L1044,909 L1041.8,911.7')
t=d('ledge-46.3'); assert t.endswith('L1052,907 L1046,903 L1044,903.6') or print(t); put('ledge-46.3',t.replace('L1046,903 L1044,903.6','L1046,907'))
for i in range(2,7): s=s.replace(f'<path id="floor-{i}" ',f'<path id="floor-{i}" data-covered="yes" ')
# edges of the small bridges: end each on the ledge there
led={i:pts(t) for i,t in re.findall(r'<path id="(ledge-[^"]*)" [^>]*? d="([^"]*)"',s)}
for i in re.findall(r'<path id="(wall-[^"]*)" [^>]*rm-s-wall_built',s):
    p=pts(d(i))
    if len(p)!=2 or LineString(p).length>16: continue
    q=list(p)
    for k in (0,1):
        c=[v for l in led.values() for v in (l[0],l[-1]) if Point(v).distance(Point(p[k]))<4.3 and Point(v).distance(LineString(p))<=1.05]
        if c: q[k]=min(c,key=lambda v:Point(v).distance(Point(p[k])))
    if q!=p:
        print(i,p,'->',q); put(i,'M%g,%g L%g,%g'%(*q[0],*q[1]))
    else: print(i,p,'as is')
open(f,'w').write(s)

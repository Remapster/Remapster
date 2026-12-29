import re,subprocess
from shapely.geometry import Polygon,Point,LineString
s=open('out/drawing.svg').read()
d=re.search(r'id="floor-1".*?d="([^"]+)"',s).group(1)
r=[[tuple(map(float,p.split(','))) for p in re.findall(r'\d+,\d+',q)] for q in d.split('Z') if q.strip()]
f=Polygon(r[0],r[1:]); print(f.is_valid,f.area/2.56)
t=subprocess.run(['./mgpy','measure.py','drops','744','824','1264','1212','--trim','all','--drawing','--json'],capture_output=True,text=True).stdout
t2=subprocess.run(['./mgpy','svgq.py','finish'],capture_output=True,text=True).stdout
n=0
for l in t2.splitlines():
    m=re.search(r'\((\d+), (\d+)\) -> \((\d+), (\d+)\)',l)
    if m:
        n+=1;a=list(map(int,m.groups()));g=LineString([a[:2],a[2:]])
        if f.buffer(-2).intersects(g): print(l)
print(n,len(t))

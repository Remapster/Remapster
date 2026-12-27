import re,subprocess,sys
from shapely import wkt
from shapely.geometry import Point,LineString
from shapely.ops import unary_union
t=subprocess.run(['./mgpy','svgq.py','floor','all'],capture_output=True,text=True).stdout
gs=[wkt.loads(m) for m in re.findall(r'(?:MULTI)?POLYGON ?\(\(.*\)\)',t)]; F=unary_union([g.buffer(0) for g in gs]); print('floor px2',F.area)
b=open('brief.md').read()
b=b[b.index('## Markers'):b.index('## The pictures')]
for n,x,y in re.findall(r'\| (\w+) \| \((\d+), (\d+)\)',b):
    d=F.distance(Point(int(x),int(y)))
    if d>0: print('marker off floor',n,x,y,round(d,1))
t=subprocess.run(['./mgpy','measure.py','drops','640','700','1540','1310','--drawing'],capture_output=True,text=True).stdout
inn=F.buffer(-3); k=0
for l in t.splitlines():
    m=re.search(r'([\d.]+) yalm down .*?([\d.]+) long +\((\d+), (\d+)\) -> \((\d+), (\d+)\)',l)
    if m:
        L=LineString([(int(m[3]),int(m[4])),(int(m[5]),int(m[6])+.1)]); k+=1
        if inn.intersects(L) and float(m[1])>1.4: print(l.strip()[:120])
print(k,'rows; truncated' if 'All of it' in t else 'rows')

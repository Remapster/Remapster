import sys; sys.path.insert(0,'scratch')
from tor import *
from shapely.geometry import Point
import subprocess, json
tor=load(); T=unary_union(list(tor.values()))
s=open('out/decor.svg').read(); C=None; area=0
for m in re.finditer(r'<path id="cliff-\d+"[^>]* d="([^"]*)"',s):
    for sub in re.split(r'(?=M)',m[1]):
        p=[tuple(map(float,a)) for a in re.findall(r'(-?[\d.]+),(-?[\d.]+)',sub)]
        if len(p)>2:
            q=Polygon(p).buffer(0); C=q if C is None else C.symmetric_difference(q)
print('line area on Tor floor', round(C.intersection(T).area,2),'of',round(C.area,1))
e=T.boundary
print('Tor edge with a line within .05 px: %.3f'%(e.intersection(C.buffer(.05)).length/e.length))
rest=e.difference(C.buffer(.05)); print('longest bare edges',sorted([(round(g.length,1),[round(v) for v in g.bounds]) for g in getattr(rest,'geoms',[rest])],reverse=True)[:8])
print('dot', sorted(((round(C.distance(Point(a,b)),1),a,b) for a in range(1330,1362) for b in range(1040,1100)),reverse=True)[:6])

import re
from shapely.geometry import LineString
s=open('preview/map.svg').read()
v=re.search(r'viewBox="([^"]+)"',s)[1]; print(v)
def L(i):
    d=re.search(r'<path id="%s"[^>]* d="([^"]+)"'%i,s)[1]
    return [LineString([tuple(map(float,p.split(','))) for p in re.findall(r'[-\d.]+,[-\d.]+',q)]) for q in d.split('M')[1:]]
r=L('wall-87')
for w in('wall-10','wall-18'): print(w,min(a.distance(b) for a in r for b in L(w))*4,'px')
print('ring size',[ (x*4) for x in max((q.bounds for q in r),key=lambda b:b[2]-b[0])])

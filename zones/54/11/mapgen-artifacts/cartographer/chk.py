import re
from shapely.geometry import Polygon
from shapely.validation import explain_validity
s=open('out/drawing.svg').read()
def g(i):
    d=re.search(r'id="%s"[^>]* d="([^"]+)"'%i,s)[1]; r=[]
    for k in d.split('M')[1:]: r.append(Polygon([tuple(map(float,p.split(','))) for p in re.findall(r'[\d.]+,[\d.]+',k)]))
    o=r[0]
    for h in r[1:]: o=o.symmetric_difference(h)
    return o
f=g('floor-5')
for i in('floor-29','floor-30'): p=g(i); print(i,explain_validity(p),'dist to floor-5',p.distance(f),p.intersection(f).area)
print(explain_validity(f),explain_validity(g('floor-20')),explain_validity(g('floor-26')))

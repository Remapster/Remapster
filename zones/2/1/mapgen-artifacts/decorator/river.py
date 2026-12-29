import re
from shapely.geometry import LineString, Point
from shapely.ops import polygonize, unary_union
s=open('drawing.svg').read(); L=[]
for t in re.findall(r'<path [^>]*>',s):
    if 'data-layer="walls"' not in t or 'rm-s-trail' in t: continue
    d=re.search(r' d="([^"]*)"',t)[1]
    p=[tuple(map(float,x)) for x in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
    if d.strip().endswith('Z'): p.append(p[0])
    L.append(LineString(p))
# closing lines a little past the three open ends
C=[[(883,497),(876,476),(960,462),(966,484)],
   [(1037,1353),(1035,1376),(1064,1380),(1065,1357)],
   [(1572,1537),(1594,1541),(1592,1590),(1570,1585)]]
F=list(polygonize(unary_union(L+[LineString(c) for c in C])))
seeds=[(950,540),(1040,800),(930,1080),(1480,1300),(1310,1300),(1520,1560),(1050,1340),(1240,1000)]
fs=[f for f in F if any(f.contains(Point(q)) for q in seeds)]
print(len(F),[(round(f.area),f.bounds,len(f.interiors)) for f in fs],[[i for i,f in enumerate(fs) if f.contains(Point(q))] for q in seeds])
r=unary_union(fs)
assert r.geom_type=='Polygon' and r.is_valid
ring=lambda c:'M'+' L'.join('%d,%d'%(round(x),round(y)) for x,y in list(c.coords)[:-1])+' Z'
d=' '.join(ring(c) for c in [r.exterior,*r.interiors])
for i in r.interiors: print('hole',[round(v) for v in i.bounds])
t=open('out/decor.svg').read()
t,n=re.subn(r'(<path id="water.river"[^>]* d=")[^"]*"',lambda m:m[1]+d+'"',t); assert n==1
t=re.sub(r'<path id="shore\.north-(east|west)"[^>]*/>\n','',t)
open('out/decor.svg','w').write(t)

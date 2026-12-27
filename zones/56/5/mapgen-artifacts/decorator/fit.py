import re,math
from shapely.geometry import LineString,Polygon
from shapely.ops import unary_union
from shapely import affinity as A
t=open('drawing.svg').read()
L={}
for m in re.finditer(r'<path id="((?:wall|ledge)[^"]*)"[^>]* d="([^"]*)"',t):
  p=[tuple(map(float,q.split(','))) for q in re.findall(r'[-\d.]+,[-\d.]+',m[2])]
  if 'Z' in m[2]: p.append(p[0])
  L[m[1]]=LineString(p)
sh=Polygon([(7.7,24.7),(20.4,21.3),(33.3,18.8),(46.3,17.1),(59.5,16.5),(72.9,16.9),(86.3,18.1),(85.7,22.7),(72.6,21.5),(59.6,21.1),(46.7,21.6),(33.8,22.7),(21.1,24.5),(8.3,27.3)])
hd=Polygon([(104,24),(80,9.5),(83,19.5),(76.5,30.5)])
ar=unary_union([sh,hd])
for name,own,xs,rs in (('west','ledge-3',range(976,990),range(68,100,2)),('east','ledge-2',range(1058,1073),range(-112,-80,2))):
  o=unary_union([g for k,g in L.items() if k!=own]); res=[]
  for x in xs:
    c=L[own].intersection(LineString([(x,1008),(x,1040)]))
    if c.is_empty: continue
    y=round(c.centroid.y)
    for r in rs:
      a=A.rotate(A.translate(ar,x-44,y-21),r,origin=(x,y)); res.append((round(a.distance(o)-1.5,1),x,y,r))
  print(name,sorted(res)[-6:])
print('free search')
for own,rs in (('ledge-3',range(40,140,3)),('ledge-1',range(-140,20,3)),('ledge-4',range(20,170,3))):
  o=unary_union([g for k,g in L.items() if k!=own]); res=[]; l=L[own]
  for i in range(2,int(l.length)-1,1):
    p=l.interpolate(i); x,y=round(p.x),round(p.y)
    for r in rs:
      a=A.rotate(A.translate(ar,x-44,y-21),r,origin=(x,y))
      x0=a.intersection(l)
      if x0.geom_type!='LineString': continue
      res.append((round(a.distance(o)-1.5,1),x,y,r))
  print(own,sorted(set(res))[-6:])

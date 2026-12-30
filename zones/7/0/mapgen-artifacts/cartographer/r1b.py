# r1: F010 the rock at the Tor's north-west corner, F011 the stubs where wall-627 meets the plain's edge
import re,shapely
from shapely.geometry import *
from shapely.ops import unary_union
s=open('scratch/prev_r1.svg').read()
rings=lambda d:[[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',z)] for z in d.split('M')[1:]]
tag=lambda i:re.search(rf'<path id="{re.escape(i)}"[^>]*/>',s)[0]
def poly(i):
    r=rings(re.search(r' d="([^"]+)"',tag(i))[1]);return Polygon(r[0],[q for q in r[1:] if len(q)>2])
n=lambda v:f'{v:.2f}'.rstrip('0').rstrip('.')
d=lambda g:' '.join('M'+' L'.join(f'{n(x)},{n(y)}' for x,y in r.coords[:-1])+' Z' for r in[g.exterior,*g.interiors])
def setd(i,t):
    global s;a=tag(i);s=s.replace(a,re.sub(r' d="[^"]+"',f' d="{t}"',a))
def put(i,g):
    P=sorted((p for p in getattr(g,'geoms',[g]) if p.geom_type=='Polygon'),key=lambda p:-p.area);print(i,[round(p.area,2) for p in P[:4]],'was',round(poly(i).area,2));setd(i,d(P[0]))
f=poly('floor-200');H=max((Polygon(r) for r in f.interiors if Polygon(r).contains(Point(1313,1103))),key=lambda z:z.area)
print([c for c in H.exterior.coords if 1258<c[0]<1269 and c[1]<1037])
rock=Polygon([(1259.5,1025.75),(1259.75,1028),(1260.25,1030.25),(1260.25,1032),(1260.5,1034),(1263,1034),(1266.25,1028.25),(1264.5,1025.75),(1262,1024.5)])
put('floor-200',f.difference(rock))
W=re.search(r' d="([^"]+)"',tag('wall-627'))[1];a='M765,972 L765,972 L766,972 L769,968 L767,969 L764,969 L769,961';z='L761,970 L758,970 L758,971 L758,972 L759,972 L759,973'
assert W.startswith(a) and W.endswith(z);setd('wall-627','M767,969 L767,966 L769,961'+W[len(a):-len(z)]+'L761,970 L758,970 L757,973')
t=re.search(r' d="([^"]+)"',tag('wall-t97330.1'))[1];setd('wall-t97330.1',t.replace('M765,972 L768,972 L774,968','M767,969 L770,970 L774,968'))
t=re.search(r' d="([^"]+)"',tag('wall-t97330'))[1];assert t.endswith('L757,973 L759,973');setd('wall-t97330',t[:-len(' L759,973')])
g=unary_union([poly('floor-100'),Polygon([(769,961),(774,961),(774,968),(770,970),(767,969),(767,966)])])
put('floor-100',g.difference(Polygon([(769,961),(767,966),(767,969),(770,970),(774,968),(774,980),(757,980),(757,973),(758,970),(761,970),(764,964)])))
open('out/drawing.svg','w').write(s)

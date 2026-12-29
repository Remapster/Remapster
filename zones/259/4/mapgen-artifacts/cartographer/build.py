from shapely.geometry import box, LineString, Polygon, Point
from shapely.ops import unary_union, linemerge
import re
B=box
# ---- floor
W=[]
def H(y,x0,x1): W.append(B(x0,y-9,x1,y+9))
def V(x,y0,y1): W.append(B(x-9,y0,x+9,y1))
H(768,576,1216);H(640,1207,1472);H(1024,576,817);H(1024,975,1344);H(1280,576,841);H(1280,960,1216);H(1408,1207,1472)
V(704,768,1024);V(832,712,768);V(960,640,1009);V(1088,768,896);V(1216,631,1417);V(832,1167,1289);V(960,1280,1408)
for x,y in((704,768),(1216,768),(704,1280),(1216,1280)):W.append(B(x-33,y-33,x+33,y+33))
for x,y in((960,768),(704,1024),(1216,1024),(960,1280)):W+=[B(x-20,y-32,x+20,y+32),B(x-32,y-20,x+32,y+20)]
# big hall and its three bent ways
W+=[B(799,1015,817,1057),B(799,1039,993,1057),B(831,1039,961,1137),B(847,1023,945,1153),
    B(951,991,993,1009),B(975,991,993,1057),B(847,1137,865,1185),B(823,1167,865,1185)]
# stone platform and its way east
W+=[B(1055,863,1121,929),B(1121,888,1152,904)]
W=unary_union(W)
# ---- canals
C=[]
for x,y in((704,768),(960,768),(1216,768),(704,1024),(1216,1024),(704,1280),(960,1280),(1216,1280),(1088,896),(1344,640),(1344,1408)):C.append(B(x-56,y-56,x+56,y+56))
C+=[B(776,968,1016,1208),B(776,736,888,800),B(800,712,864,740),B(1032,736,1144,800),B(1056,790,1120,824),
 B(1032,992,1144,1056),B(1032,1248,1144,1312),
 B(672,840,736,952),B(928,840,992,952),B(1184,840,1248,952),B(1184,1096,1248,1208),
 B(576,736,632,800),B(576,992,632,1056),B(576,1248,632,1312),B(928,640,992,696),B(928,1352,992,1408),
 B(1288,992,1344,1056),B(1416,608,1472,672),B(1416,1376,1472,1440),
 B(1184,608,1272,672),B(1184,608,1248,696),B(1184,1376,1272,1440),B(1184,1352,1248,1440),
 B(776,1248,864,1312),B(800,1224,864,1312)]
for x,ys in((640,(768,1024,1280)),(768,(768,1024,1280)),(896,(768,)),(1024,(768,1024,1280)),(1152,(768,1024,1280)),(1280,(640,1024,1408)),(1408,(640,1408))):
  for y in ys:C.append(B(x-8,y-16,x+8,y+16))
for y,xs in((832,(704,960,1088,1216)),(960,(704,960,1216)),(704,(960,1216)),(1344,(960,1216)),(1088,(1216,)),(1216,(832,1216))):
  for x in xs:C.append(B(x-16,y-8,x+16,y+8))
C=unary_union(C).difference(B(1121,880,1144,912))
low=[B(1335,584,1353,696),B(1335,1352,1353,1464)]
ends=[B(568,759,584,777),B(568,1015,584,1033),B(568,1271,584,1289),B(951,632,969,648),B(823,704,841,720),B(1464,631,1480,649),
      B(1336,1015,1352,1033),B(1464,1399,1480,1417),B(951,1400,969,1416)]
def lines(g):
  if g.is_empty:return []
  if g.geom_type!='LineString':
    g=[k for k in g.geoms if k.length>.01]; 
    g=linemerge(g) if len(g)>1 else g[0]
  return list(g.geoms) if hasattr(g,'geoms') else [g]
def path(c,close=False):
  c=[(int(round(x)),int(round(y))) for x,y in c]
  cl=c[0]==c[-1]
  pts=c[:-1] if cl else c
  out=[]
  n=len(pts)
  for i,p in enumerate(pts):
    if cl or 0<i<n-1:
      a,b=pts[i-1],pts[(i+1)%n]
      if (p[0]-a[0])*(b[1]-p[1])==(p[1]-a[1])*(b[0]-p[0]):continue
    out.append(p)
  return 'M'+' L'.join('%d,%d'%p for p in out)+(' Z' if cl else '')
E=unary_union([e.boundary.intersection(e) for e in []]) if 0 else None
wl=[];fl=[]
polys=list(W.geoms) if hasattr(W,'geoms') else [W]
print('floor pieces',len(polys),[len(p.interiors) for p in polys])
# passage ends: the short closing side of the way is left open
endl=unary_union([LineString(s) for s in(((576,759),(576,777)),((576,1015),(576,1033)),((576,1271),(576,1289)),((951,640),(969,640)),((823,712),(841,712)),
  ((1472,631),(1472,649)),((1344,1015),(1344,1033)),((1472,1399),(1472,1417)),((951,1408),(969,1408)))])
edge=lines(unary_union([r for p in polys for r in [p.exterior,*p.interiors]]).difference(endl))
cb=unary_union([r for p in (C.geoms if hasattr(C,'geoms') else [C]) for r in [p.exterior,*p.interiors]])
outer=lines(cb.difference(unary_union([W]+low)))
S='rm-s-wall_built'
def P(d,layer,cls,x=''):return f'<path id="auto" class="{cls}" data-layer="{layer}"{x} d="{d}"/>'
fp=[P(' '.join(path(r.coords) for r in [p.exterior,*p.interiors]),'floor-L0','rm-f-floor_built',' fill-rule="evenodd"') for p in polys]
way=fp+[P(path(l.coords),'walls',S) for l in edge]
can=[P(path(l.coords),'walls',S) for l in outer]
can+=[P(path(B(x-8,y-8,x+8,y+8).exterior.coords),'walls',S) for x,y in((832,1024),(960,1024),(832,1152),(960,1152))]
def cross(y):
  o=[]
  for a,b in((y-56,y-9),(y+9,y+56)):
    o.append(P(f'M1335,{a} L1353,{a} L1353,{b} L1335,{b} Z','floor-L0','rm-f-floor_built'))
  for x in(1335,1353):
    o+=[P(f'M{x},{a} L{x},{b}','walls',S,' data-unreached="1"') for a,b in((y-56,y-9),(y+9,y+56))]
    o.append(P(f'M{x},{y-9} L{x},{y+9}','walls-hidden',S,' data-unreached="1"'))
  for a,b in((y-88,y-56),(y+56,y+88)):o.append(P(f'M1335,{a} L1353,{a} L1353,{b} L1335,{b} Z','context','rm-f-floor_built',' data-covered="yes"'))
  return o
D=32
ctx=[(576-D,759,576,777),(576-D,1015,576,1033),(576-D,1271,576,1289),(951,640-D,969,640),(823,712-D,841,712),(1472,631,1472+D,649),(1344,1015,1344+D,1033),(1472,1399,1472+D,1417),(951,1408,969,1408+D)]
pas=[P(path(B(*b).exterior.coords),'context','rm-f-floor_built',' data-covered="yes"') for b in ctx]
n=[0]
def fix(l):
  r=[]
  for s in l:
    n[0]+=1; r.append('  '+s.replace('id="auto"','id="%s-%d"'%('floor' if '-f-' in s else 'wall',n[0])))
  return '\n'.join(r)
g=lambda i,t,l:f'<g id="{i}" data-name="{t}">\n{fix(l)}\n</g>\n'
src=open('drawing.svg').read()
open('out/drawing.svg','w').write(src.replace('</svg>',g('passages','Passages',pas)+g('crossing-north-east','North-east crossing',cross(640))+g('crossing-south-east','South-east crossing',cross(1408))+g('walkways','Walkways',way)+g('canals','Canals',can)+'</svg>'))
print(len(edge),len(outer))

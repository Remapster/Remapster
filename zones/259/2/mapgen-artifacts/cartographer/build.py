import re
from shapely.geometry import box, LineString, Polygon
from shapely.ops import unary_union, linemerge
from shapely.geometry.polygon import orient
B=lambda *r:unary_union([box(*x) for x in r])
walk=B((576,759,1376,777),(983,640,1001,1004),(1239,768,1257,1004),(727,768,745,905),(727,887,800,905),
 (703,735,769,801),(959,735,1025,801),(1215,735,1281,801),
 *[r for x in (704,960,1216) for r in ((x,1004,x+64,1044),(x+12,992,x+52,1056))],
 (740,1015,873,1033),(855,1015,873,1137),(855,1119,897,1137),(879,1119,897,1170),
 (1000,1015,1376,1033),(983,1040,1001,1137),(959,1119,1001,1137),(959,1119,977,1170),
 (863,1167,993,1265),(879,1151,977,1281),
 (831,1247,870,1265),(831,1247,849,1289),(760,1271,849,1289),(703,1247,769,1313),
 (959,1260,977,1313),(959,1295,1025,1313),(1007,1271,1025,1313),(1007,1271,1376,1289),(1215,1247,1281,1313),
 (983,1300,1001,1408))
sq=[(680,712,792,824),(936,712,1048,824),(1192,712,1304,824),(680,968,792,1080),(936,968,1048,1080),(1192,968,1304,1080),
 (680,1224,792,1336),(1192,1224,1304,1336),(808,1096,1048,1336)]
canal=B(*sq,(808,736,920,800),(1064,736,1176,800),(1320,736,1376,800),(1064,992,1176,1056),(1320,992,1376,1056),
 (1064,1248,1176,1312),(1320,1248,1376,1312),(960,640,1024,696),(960,1352,1024,1408),
 (704,840,768,928),(704,864,792,928),(960,840,1024,952),(1216,840,1280,952),(808,992,896,1056),(832,992,896,1080),
 (792,752,808,784),(920,752,936,784),(1048,752,1064,784),(1176,752,1192,784),(1304,752,1320,784),
 (792,1008,808,1040),(1048,1008,1064,1040),(1176,1008,1192,1040),(1304,1008,1320,1040),
 (792,1264,808,1296),(1048,1264,1064,1296),(1176,1264,1192,1296),(1304,1264,1320,1296),
 (976,696,1008,712),(720,824,752,840),(976,824,1008,840),(1232,824,1264,840),(976,952,1008,968),(1232,952,1264,968),
 (792,880,800,912),(848,1080,880,1096),(976,1080,1008,1096),(976,1336,1008,1352))
ctx=[('north-gate',(983,608,1001,640)),('northeast-gate',(1376,759,1408,777)),('east-gate',(1376,1015,1408,1033)),
 ('southeast-gate',(1376,1271,1408,1289)),('south-gate',(983,1408,1001,1440)),('west-gate-walk',(800,887,832,905)),('west-corridor',(544,759,576,777))]
assert walk.geom_type=='Polygon' and canal.geom_type=='Polygon'
areas=[('west-corridor','West Corridor',(500,740,679.9,790)),
('northwest-chamber','Northwest Chamber',(680,700,800,832)),('north-corridor-west','North Corridor, West',(800,700,928,832)),
('north-chamber','North Chamber',(928,704,1056,832)),('north-corridor-east','North Corridor, East',(1056,700,1184,832)),
('northeast-chamber','Northeast Chamber',(1184,700,1312,832)),('northeast-gate','Northeast Gate',(1312,700,1420,832)),
('north-gate','North Gate',(940,600,1040,704)),('west-gate-walk','West Gate Walk',(690,832,840,940)),
('middle-corridor','Middle Corridor',(940,832,1040,960)),('east-corridor','East Corridor',(1200,832,1300,960)),
('west-chamber','West Chamber',(670,960,800,1088)),('west-walk','West Walk',(800,980,930,1088)),
('middle-chamber','Middle Chamber',(930,960,1056,1088)),('middle-corridor-east','Middle Corridor, East',(1056,960,1184,1088)),
('east-chamber','East Chamber',(1184,960,1312,1088)),('east-gate','East Gate',(1312,960,1420,1088)),
('southwest-chamber','Southwest Chamber',(670,1200,800,1344)),('large-hall','Large Hall',(800,1088,1056,1344)),
('south-corridor','South Corridor',(1056,1200,1184,1344)),('southeast-chamber','Southeast Chamber',(1184,1200,1312,1344)),
('southeast-gate','Southeast Gate',(1312,1200,1420,1344)),('south-gate','South Gate',(930,1344,1060,1450))]
traced=[]
for i,d in re.findall(r'id="(wall-t\w+)".*? d="([^"]+)"',open('walls.svg').read()):
  p=[tuple(map(float,q)) for q in re.findall(r'(-?[\d.]+),(-?[\d.]+)',d)]
  if d.strip().endswith('Z'): p.append(p[0])
  traced.append((i,LineString(p)))
lines=walk.boundary.difference(canal.boundary.buffer(.1)) .difference(box(1375.9,0,1377,2048)).difference(box(0,0,2048,640.0)).difference(box(0,1408,2048,2048)).difference(box(575.9,759.1,576.1,776.9)).difference(box(799.9,887.1,800.1,904.9))
outer=canal.boundary.difference(walk.buffer(-.01)).difference(B(*[(x0-.1,y0+.01,x1,y1-.01) if x1-x0>y1-y0 else (x0+.01,y0-.1,x1-.01,y1+.1) for _,(x0,y0,x1,y1) in ctx]))
def parts(g):
  if g.is_empty: return []
  if g.geom_type=='LineString': return [g]
  m=linemerge([x for x in g.geoms if x.geom_type=='LineString']); return [m] if m.geom_type=='LineString' else list(m.geoms)
def d(cs,z=False):
  r=[(round(x),round(y)) for x,y in cs]
  o=[]
  for p in r:
    if not o or p!=o[-1]: o.append(p)
  k=1
  while k<len(o)-1:
    a,b,c=o[k-1:k+2]
    if (b[0]-a[0])*(c[1]-b[1])==(b[1]-a[1])*(c[0]-b[0]): o.pop(k)
    else: k+=1
  if o[0]==o[-1]:
    z=True;o.pop()
    a,b,c=o[-1],o[0],o[1]
    if (b[0]-a[0])*(c[1]-b[1])==(b[1]-a[1])*(c[0]-b[0]): o.pop(0)
  return 'M'+' L'.join(f'{x},{y}' for x,y in o)+(' Z' if z else '')
used=set();n=0;out=[]
rings=lambda p:' '.join(d(r.coords) for r in [orient(p).exterior,*orient(p).interiors])
out.append(f'<g id="walkways" data-name="Walkways">\n<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{rings(walk)}"/>\n</g>')
for a,name,r in areas:
  s=[]
  for q,rr in ctx:
    if q==a: x0,y0,x1,y1=rr; s.append(f'<path id="floor-{[c[0] for c in ctx].index(a)+2}" class="rm-f-floor_built" data-layer="context" data-covered="yes" d="M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z"/>')
  for g in (outer,lines):
    for l in parts(g.intersection(box(*r))):
      if l.length<2: continue
      b=l.buffer(4); best=max((t for t in traced if t[0] not in used),key=lambda t:t[1].intersection(b).length)
      if best[1].intersection(b).length>.3*min(l.length,best[1].length): i=best[0]; used.add(i)
      else: n+=1; i=f'wall-{n}'
      s.append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d(l.coords)}"/>')
  out.append(f'<g id="{a}" data-name="{name}">\n'+'\n'.join(s)+'\n</g>')
src=open('drawing.svg').read()
open('out/drawing.svg','w').write(src.replace('</svg>','\n'.join(out)+'\n</svg>'))

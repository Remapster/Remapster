import re
from shapely.geometry import box, LineString, MultiLineString, Polygon
from shapely.ops import unary_union, linemerge
R='./'
U=lambda L: unary_union([box(*b) for b in L])
floor=U([(1391,712,1409,808),(1368,820,1432,860),(1380,808,1420,872),
(1263,831,1368,849),(1263,831,1281,953),(1263,935,1305,953),(1287,935,1305,1001),(1273,983,1305,1001),
(1143,983,1273,1081),(1159,967,1257,1097),(1239,1097,1257,1129),(1239,1111,1305,1129),(1287,1087,1305,1129),(1287,1087,1367,1105),
(1367,1063,1433,1129),(1391,1129,1409,1209),(1367,1191,1409,1209),(1367,1191,1385,1257),(1367,1239,1399,1257),
(1433,1087,1624,1105),(1519,983,1537,1087),(1495,983,1537,1001),(1495,935,1513,1001),(1495,935,1527,953),
(1527,855,1657,953),(1543,839,1641,969),(1543,807,1561,839),(1495,807,1561,825),(1495,807,1513,849),(1432,831,1513,849),
(1624,1076,1688,1116),(1636,1064,1676,1128),(1688,1087,1784,1105),
(1399,1239,1529,1337),(1415,1223,1513,1353),(1415,1353,1433,1385),(1367,1367,1433,1385),(1367,1343,1385,1385),(1176,1343,1385,1361),
(1495,1353,1513,1385),(1495,1367,1561,1385),(1543,1343,1561,1385),(1543,1343,1623,1361),
(1623,1319,1689,1385),(1689,1343,1717,1361),(1112,1332,1176,1372),(1124,1320,1164,1384)])
wells=[[(1416,1320),(1432,1320),(1432,1336),(1456,1336),(1456,1296),(1416,1296)],
[(1472,1296),(1512,1296),(1512,1320),(1496,1320),(1496,1336),(1472,1336)],
[(1456,1280),(1416,1280),(1416,1256),(1432,1256),(1432,1240),(1456,1240)],
[(1512,1256),(1496,1256),(1496,1240),(1472,1240),(1472,1280),(1512,1280)]]
floor=floor.difference(unary_union([Polygon(w) for w in wells]))
chan=U([(1368,712,1432,768),(1384,768,1416,784),(1344,784,1456,896),(1328,824,1344,856),(1240,808,1328,872),(1240,808,1304,896),
(1256,896,1288,912),(1088,912,1328,1152),(1328,1080,1344,1112),(1344,1040,1456,1152),(1384,1152,1416,1168),(1344,1168,1584,1408),
(1456,824,1472,856),(1472,784,1712,1024),(1512,1024,1544,1040),(1472,1064,1584,1128),(1496,1040,1560,1064),(1456,1080,1472,1112),
(1584,1080,1600,1112),(1600,1040,1712,1152),(1712,1080,1728,1112),(1728,1064,1784,1128),
(1200,1336,1216,1368),(1216,1320,1328,1384),(1328,1336,1344,1368),(1088,1296,1200,1408),(1584,1336,1600,1368),(1600,1296,1712,1408)])
assert floor.geom_type==chan.geom_type=='Polygon'
areas=[('north-passage','North Passage',(1360,600,1440,776)),('north-chamber','North Chamber',(1336,776,1464,900)),
('north-west-walk','North-West Walk',(1236,800,1336,904)),('west-chamber','West Chamber',(1080,904,1336,1160)),
('centre-chamber','Centre Chamber',(1336,1032,1464,1160)),('north-east-chamber','North-East Chamber',(1464,780,1720,1032)),
('east-walk','East Walk',(1464,1032,1592,1132)),('east-chamber','East Chamber',(1592,1032,1720,1160)),
('east-passage','East Passage',(1720,1050,1900,1140)),('south-chamber','South Chamber',(1336,1160,1592,1416)),
('south-west-chamber','South-West Chamber',(1080,1290,1208,1416)),('south-west-walk','South-West Walk',(1208,1310,1336,1390)),
('south-east-chamber','South-East Chamber',(1592,1290,1730,1416))]
tr=[]
for m in re.finditer(r'id="wall-(t\w+)".*? d="([^"]+)"',open(R+'walls.svg').read()):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'[\d.]+,[\d.]+',m[2])]
    if m[2].strip().endswith('Z'): p.append(p[0])
    tr.append((m[1],LineString(p)))
used=set()
def tid(g):
    b=[(g.intersection(t.buffer(3)).length,i) for i,t in tr if i not in used and t.intersection(g.buffer(3)).length>.5*t.length]
    b=[x for x in b if x[0]>8]
    if not b: return None
    used.add(max(b)[1]); return max(b)[1]
n=[0]; cn={"north-passage":2,"east-passage":3}
def d(cs,closed):
    c=[(round(x),round(y)) for x,y in cs]
    if closed: c=c[:-1]
    return 'M'+' L'.join(f'{x},{y}' for x,y in c)+(' Z' if closed else '')
def pieces(g):
    if g.is_empty: return []
    gs=[g] if g.geom_type=='LineString' else [h for h in g.geoms if h.geom_type=='LineString']
    m=linemerge(MultiLineString(gs)) if len(gs)>1 else gs[0]
    out=[m] if m.geom_type=='LineString' else list(m.geoms)
    return [h.simplify(0) for h in out if h.length>1]
def emit(g,kind):
    out=[]
    for l in pieces(g):
        i=tid(l)
        if not i: n[0]+=1; i=str(n[0])
        out.append(f'<path id="{kind}-{i}" class="rm-s-wall_built" data-layer="walls" d="{d(l.coords,l.is_ring)}"/>')
    return out
ledges=floor.boundary.difference(unary_union([LineString([(1391,712),(1409,712)]),LineString([(1784,1087),(1784,1105)])]))
outer=chan.boundary.difference(floor.buffer(0.01))
fd=' '.join(d(r.coords,True) for r in [floor.exterior,*floor.interiors])
s=open(R+'drawing.svg').read().rstrip(); s=s[:s.rindex('</svg>')]
s+='<g id="walkways" data-name="Walkways">\n<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="'+fd+'"/>\n</g>\n'
ctx={'north-passage':'M1391,712 L1391,676 L1409,676 L1409,712 Z','east-passage':'M1784,1087 L1820,1087 L1820,1105 L1784,1105 Z'}
for i,nm,b in areas:
    s+=f'<g id="{i}" data-name="{nm}">\n'
    if i in ctx: s+=f'<path id="floor-{cn[i]}" class="rm-f-floor_built" data-layer="context" d="{ctx[i]}"/>\n'
    B=box(*b); s+='\n'.join(emit(outer.intersection(B),'wall')+emit(ledges.intersection(B),'ledge'))+'\n</g>\n'
# nothing lost by the split into areas
A=unary_union([box(*b) for *_,b in areas]); print('left out by areas:',outer.difference(A).length,ledges.difference(A).length)
open(R+'out/drawing.svg','w').write(s+'</svg>\n')

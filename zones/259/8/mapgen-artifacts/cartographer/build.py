import re
from shapely.geometry import box,Polygon
from shapely.geometry.polygon import orient
from shapely.ops import unary_union
S='out/drawing.svg'
# chambers: id, name, rects of the basin
C=[('west-gate','West Gate',[(672,864,728,928)]),
('west-platform','West Platform',[(744,840,856,952)]),
('northwest-bend','Northwest Bend',[(872,864,960,928),(896,928,960,952)]),
('middle-platform','Middle Platform',[(872,968,984,1080)]),
('west-junction','West Junction',[(896,1096,960,1120),(872,1120,984,1184)]),
('west-stone-platform','West Stone Platform',[(744,1096,856,1208)]),
('south-corridor','South Corridor',[(768,1224,832,1336),(832,1248,856,1312)]),
('south-platform','South Platform',[(872,1224,984,1336)]),
('southwest-platform','Southwest Platform',[(744,1352,856,1464)]),
('southwest-gate','Southwest Gate',[(672,1376,728,1440)]),
('great-hall','Great Hall',[(1000,1096,1240,1336)]),
('north-corridor','North Corridor',[(1024,968,1088,1080)]),
('north-stone-platform','North Stone Platform',[(1000,840,1112,952)]),
('north-gate','North Gate',[(1024,768,1088,824)]),
('northeast-hall','Northeast Hall',[(1128,840,1368,1080)]),
('east-platform','East Platform',[(1256,1096,1368,1208)])]
T=[(728,880,744,912),(856,880,872,912),(912,952,944,968),(912,1080,944,1096),(856,1136,872,1168),(984,1136,1000,1168),
(784,1208,816,1224),(856,1264,872,1296),(984,1264,1000,1296),(784,1336,816,1352),(728,1392,744,1424),(1040,1080,1072,1096),
(1040,952,1072,968),(1040,824,1072,840),(1112,880,1128,912),(1168,1080,1200,1096),(1296,1080,1328,1096)]
basin=unary_union([box(*r) for _,_,q in C for r in q]+[box(*r) for r in T])
shell=[(672,887),(767,887),(767,863),(833,863),(833,887),(937,887),(937,991),(961,991),(961,1057),(937,1057),(937,1143),
(1023,1143),(1023,1119),(1047,1119),(1047,928),(1036,928),(1036,916),(1024,916),(1024,876),(1036,876),(1036,864),(1047,864),(1047,768),
(1065,768),(1065,864),(1076,864),(1076,876),(1088,876),(1088,887),(1151,887),(1151,863),(1217,863),(1217,895),(1297,895),(1297,911),(1313,911),
(1313,991),(1345,991),(1345,1057),(1321,1057),(1321,1119),(1345,1119),(1345,1185),(1279,1185),(1279,1119),(1303,1119),(1303,1039),(1327,1039),
(1327,1009),(1297,1009),(1297,1025),(1199,1025),(1199,1009),(1169,1009),(1169,1039),(1193,1039),(1193,1137),(1169,1137),(1169,1167),(1185,1167),
(1185,1265),(1169,1265),(1169,1281),(1071,1281),(1071,1265),(1041,1265),(1041,1289),(961,1289),(961,1313),(895,1313),(895,1289),(809,1289),
(809,1375),(833,1375),(833,1441),(767,1441),(767,1417),(672,1417),(672,1399),(767,1399),(767,1375),(791,1375),(791,1184),(780,1184),(780,1172),
(768,1172),(768,1132),(780,1132),(780,1120),(820,1120),(820,1132),(832,1132),(832,1143),(919,1143),(919,1057),(895,1057),(895,991),(919,991),
(919,905),(833,905),(833,929),(767,929),(767,905),(672,905)]
h1=[(1065,928),(1076,928),(1076,916),(1088,916),(1088,905),(1169,905),(1169,881),(1199,881),(1199,911),(1183,911),(1183,991),(1151,991),
(1151,1057),(1175,1057),(1175,1119),(1151,1119),(1151,1151),(1089,1151),(1089,1119),(1065,1119)]
h2=[(809,1184),(820,1184),(820,1172),(832,1172),(832,1161),(1041,1161),(1041,1137),(1071,1137),(1071,1167),(1055,1167),(1055,1247),
(1023,1247),(1023,1271),(961,1271),(961,1247),(895,1247),(895,1271),(809,1271)]
walk=orient(Polygon(shell,[h1,h2])); assert walk.is_valid and basin.covers(walk), basin
def d(cs,close=False): return 'M'+' L'.join(f'{int(x)},{int(y)}' for x,y in cs)+(' Z' if close else '')
polys={i:unary_union([box(*r) for r in q]) for i,_,q in C}
from shapely.geometry import Point
def area(a,b):
    m=Point((a[0]+b[0])/2,(a[1]+b[1])/2)
    return min(polys,key=lambda k:(round(polys[k].distance(m),3),k))
gates=[((672,887),(672,905)),((672,1399),(672,1417)),((1047,768),(1065,768))]
def isgate(a,b): return {a,b} in [set(g) for g in gates]
def cutouter(a,b):   # open the outer wall at the gates
    for g,h in gates:
        if a[0]==b[0]==g[0] and min(a[1],b[1])<g[1]<max(a[1],b[1]) or a[1]==b[1]==g[1]==h[1] and min(a[0],b[0])<g[0]<max(a[0],b[0]):
            p,q=(g,h) if abs(a[0]-g[0])+abs(a[1]-g[1])<abs(a[0]-h[0])+abs(a[1]-h[1]) else (h,g)
            return [(a,p),(q,b)]
    return [(a,b)]
out={i:[] for i in polys}; 
def emit(segs):
    runs=[]
    for a,b in segs:
        k=area(a,b)
        if runs and runs[-1][0]==k and runs[-1][1][-1]==a: runs[-1][1].append(b)
        else: runs.append([k,[a,b]])
    if len(runs)>1 and runs[0][0]==runs[-1][0] and runs[-1][1][-1]==runs[0][1][0]:
        runs[0][1]=runs.pop()[1]+runs[0][1][1:]
    for k,c in runs: out[k].append(d(c[:-1],True) if c[0]==c[-1] else d(c))
def segs(r):
    c=[(int(x),int(y)) for x,y in r.coords]; return list(zip(c,c[1:]))
b=basin.simplify(0)
for r in [b.exterior,*b.interiors]: emit([s for a,e in segs(r) for s in cutouter(a,e)])
for r in [walk.exterior,*walk.interiors]: emit([s for s in segs(r) if not isgate(*s)])
ctx={'west-gate':(640,887,672,905),'southwest-gate':(640,1399,672,1417),'north-gate':(1047,736,1065,768)}
n=0; g=['<g id="walkways" data-name="Walkways">\n<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="%s"/>\n</g>'%' '.join(d(list(r.coords)[:-1],True) for r in [walk.exterior,*walk.interiors])]
f=1
for i,name,_ in C:
    L=[f'<g id="{i}" data-name="{name}">']
    if i in ctx:
        f+=1;x,y,X,Y=ctx[i]; L.append(f'<path id="floor-{f}" class="rm-f-floor_built" data-layer="context" d="M{x},{y} L{X},{y} L{X},{Y} L{x},{Y} Z"/>')
    for p in out[i]:
        n+=1; L.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{p}"/>')
    g.append('\n'.join(L+['</g>']))
s=open('drawing.svg').read()
open(S,'w').write(s.replace('</svg>','\n'.join(g)+'\n</svg>'))
print(n)

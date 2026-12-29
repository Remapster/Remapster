import re
from shapely.geometry import box,LineString,MultiLineString,Point
from shapely.ops import unary_union,linemerge
from lxml import etree
U=lambda s:unary_union([box(*map(int,r.split(','))) for r in s.split()])
# floor: x0,y0,x1,y1
F=U("672,759,785,777 767,759,785,801 767,783,815,801 799,783,929,881 815,767,913,897 815,881,833,929 791,911,833,929 791,911,809,992 "
"895,881,913,929 895,911,961,929 943,887,961,929 943,887,1023,905 919,911,937,1119 768,1004,832,1044 780,992,820,1056 "
"1023,863,1089,929 1047,929,1065,1009 1023,991,1065,1009 1023,991,1041,1057 1023,1039,1071,1057 1055,1039,1185,1137 1071,1023,1169,1153 "
"1169,1039,1217,1057 1199,991,1217,1057 1175,991,1217,1009 1175,911,1193,1009 1151,911,1193,929 1151,863,1169,929 1151,863,1199,881 "
"1183,783,1313,881 1199,767,1297,897 1169,1119,1217,1137 1199,1119,1217,1185 1175,1167,1217,1185 1175,1167,1193,1289 1088,1271,1193,1289 "
"1024,1260,1088,1300 1036,1248,1076,1312 1047,1312,1065,1408 1071,1137,1089,1185 1023,1167,1089,1185 1023,1143,1041,1185 961,1143,1041,1161 "
"895,1119,961,1185 791,1143,895,1161 791,1143,809,1247 767,1247,833,1313 672,1271,767,1289")
H=U("1200,784,1240,824 1256,784,1296,824 1200,840,1240,880 1256,840,1296,880").difference(U("1200,784,1216,800 1280,784,1296,800 1200,864,1216,880 1280,864,1296,880"))
F=F.difference(H)
assert F.geom_type=='Polygon'
A=[("north-west-gate","North-west gate","672,736,728,800","600,700,736,860"),
("north-west-hall","North-west hall","744,712,984,952","736,700,992,960"),
("west-platform","West platform","744,968,856,1080","700,960,876,1100"),
("middle-corridor","Middle corridor","896,968,960,1080","876,960,980,1088"),
("north-chamber","North chamber","1000,840,1112,952","992,800,1120,960"),
("north-east-hall","North-east hall","1128,712,1368,952","1120,700,1400,960"),
("central-hall","Central hall","1000,968,1240,1208","992,960,1300,1216"),
("middle-chamber","Middle chamber","872,1096,984,1208","864,1088,992,1216"),
("west-corridor","West corridor","768,1120,856,1184 768,1120,832,1208","700,1100,864,1216"),
("south-west-chamber","South-west chamber","744,1224,856,1336","736,1216,900,1400"),
("south-west-gate","South-west gate","672,1248,728,1312","600,1216,736,1400"),
("south-platform","South platform","1000,1224,1112,1336","960,1216,1120,1344"),
("east-corridor","East corridor","1128,1248,1216,1312 1152,1224,1216,1312","1120,1216,1300,1344"),
("south-gate","South gate","1024,1352,1088,1408","960,1344,1120,1500")]
tr=[(e.get('id'),e.get('d')) for e in etree.parse('walls.svg').iter('{*}path')]
def tl(d):
    p=[tuple(map(float,q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+',d)]
    return LineString(p+([p[0]] if 'Z' in d else []))
tr=[(i,tl(d)) for i,d in tr]; used=set()
mouth=U("671,759,673,777 671,1271,673,1289 1047,1407,1065,1409")
edge=MultiLineString([F.exterior,*F.interiors])
edge=unary_union([l for l in edge.geoms]).difference(unary_union([LineString([(672,759),(672,777)]),LineString([(672,1271),(672,1289)]),LineString([(1047,1408),(1065,1408)])]))
def lines(g):
    if g.is_empty:return []
    g=linemerge([x for x in getattr(g,'geoms',[g]) if x.geom_type=='LineString']) if hasattr(g,'geoms') else g
    return [x.simplify(0.01) for x in getattr(g,'geoms',[g]) if x.length>1]
def d(c,close):
    c=[f"{round(x)},{round(y)}" for x,y in c]
    return "M"+" L".join(c[:-1] if close else c)+(" Z" if close else "")
def ring(r):
    c=list(LineString(r).simplify(0.01).coords)[:-1]
    c=[p for i,p in enumerate(c) if not((c[i-1][0]==p[0]==c[(i+1)%len(c)][0])or(c[i-1][1]==p[1]==c[(i+1)%len(c)][1]))]
    return d(c+[c[0]],True)
n=0;out=[];seen=None
out.append('<g id="walkways" data-name="Walkways and halls">\n<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="'+" ".join(ring(r) for r in [F.exterior,*F.interiors])+'"/>')
for k,(b) in enumerate(["640,759,672,777","640,1271,672,1289","1047,1408,1065,1440"]):
    x0,y0,x1,y1=b.split(',')
    out.append(f'<path id="floor-{k+2}" class="rm-f-floor_built" data-layer="context" d="M{x0},{y0} L{x1},{y0} L{x1},{y1} L{x0},{y1} Z"/>')
out.append('</g>')
for gid,name,b,reg in A:
    out.append(f'<g id="{gid}" data-name="{name}">')
    L=lines(edge.intersection(U(reg)))+lines(LineString(U(b).exterior.coords).difference(F))
    for l in sorted(L,key=lambda l:-l.length):
        best=max(((l.intersection(t.buffer(3)).length,i) for i,t in tr if i not in used),default=(0,0))
        if best[0]>.3*l.length: i=best[1];used.add(i)
        else: n+=1;i=f'wall-{n}'
        cl=l.coords[0]==l.coords[-1]
        out.append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{ring(l.coords) if cl else d(l.coords,False)}"/>')
    out.append('</g>')
s=open('drawing.svg').read()
open('out/drawing.svg','w').write(s.replace('</svg>',"\n".join(out)+'\n</svg>'))
print(n,len(used),F.area)

# one quarter of the map, turned about the shaft's centre; writes out/drawing.svg
import re
from shapely.geometry import Polygon, LineString, box, Point
from shapely.ops import unary_union, linemerge
CX,CY=1120,864
def rot(p,k):
    x,y=p[0]-CX,p[1]-CY
    for _ in range(k): x,y=-y,x
    return (x+CX,y+CY)
R=lambda ps,k:[rot(p,k) for p in ps]
W=7
def way(ps): return LineString(ps).buffer(W,cap_style=2,join_style=2,mitre_limit=5)
def octa(c):
    x,y=c; a,b=23,14
    return Polygon([(x-b,y-a),(x+b,y-a),(x+a,y-b),(x+a,y+b),(x+b,y+a),(x-b,y+a),(x-a,y+b),(x-a,y-b)])
corner=[(461,205),(507,205),(525,218),(563,218),(581,205),(627,205),(627,248),(614,264),(614,318),(585,347),(572,358),(520,358),(504,371),(461,371),(461,330),(474,314),(474,264),(461,248)]
# (614,318)-(585,347) is one straight 45 degree wall; the slanting way opens in its middle
large=[(1037,200),(1051,186),(1094,186),(1104,196),(1112,196),(1112,180),(1128,180),(1128,196),(1136,196),(1146,186),(1189,186),(1203,200),(1203,246),(1190,259),(1190,331),(1203,344),(1203,371),(1037,371),(1037,344),(1050,331),(1050,259),(1037,246)]
largeW=[p for p in large if p[1]!=180]   # west: the way to the far chamber takes the gate's place
long_=[(973,453),(984,442),(1064,442),(1075,453),(1075,504),(1062,517),(1062,588),(1075,601),(1075,627),(973,627),(973,601),(986,588),(986,517),(973,504)]
square=[(832+x,768+y) for x,y in [(-51,-51),(-13,-51),(-7,-42),(7,-42),(13,-51),(51,-51),(51,-13),(42,-7),(42,7),(51,13),
 (51,51),(13,51),(7,42),(-7,42),(-13,51),(-51,51),(-51,13),(-42,7),(-42,-7),(-51,-13)]]  # F004: the wall comes in mid-side
CH=[(416,160),(736,224),(800,288),(928,288),(800,416),(928,416),(544,480),(608,544),(736,544),(608,672),(736,672),(992,736),(928,864)]
WY=[[(416,160),(416,224),(461,224)],[(627,224),(736,224),(736,288),(800,288)],[(800,288),(928,288),(928,416),(800,416),(800,281)],
 [(928,288),(928,224),(1037,224)],[(928,416),(928,480),(973,480)],[(1075,480),(1120,480),(1120,371)],[(992,627),(992,736),(883,736)],
 [(1056,627),(1056,672),(1120,672)],[(800,717),(800,672),(736,672)],[(883,800),(928,800),(928,864)],[(627,800),(781,800)],[(928,864),(1048,864)],
 [(480,371),(480,480),(544,480)],[(590,333),(608,351),(608,480),(544,480)],[(544,480),(544,544),(608,544)],[(608,544),(736,544),(736,672),(608,672),(608,537)],
 [(608,672),(480,672),(480,781)]]
PL=[(1048,857),(1059,846),(1077,864),(1059,882),(1048,871)]
HOLES=[(928,416),(1312,352),(672,1056),(1504,1056),(800,1248),(1440,1312)]
HO=[(-6,2),(0,-1),(6,3),(4,9),(0,12),(-4,9)]
q=['north-west','north-east','south-east','south-west']; side=['north','east','south','west']
A={}
for k in range(4):
    A[f'corner-hall-{q[k]}']=Polygon(R(corner,k))
    A[f'large-hall-{side[k]}']=Polygon(R(largeW if k==3 else large,k))
    A[f'long-hall-{side[k]}']=Polygon(R(long_,k))
    A[f'square-hall-{["west","north","east","south"][k]}']=Polygon(R(square,k))
halls=unary_union(list(A.values()))
LN=unary_union([LineString(R(w,k)) for w in WY for k in range(4)]+[LineString([(352,864),(452,864)])])
def cham(c):  # on a side with a corridor the slanting walls run on into it
    g=octa(c)
    for k in range(4):
        t=[(-23,-14),(-30,-7),(-30,7),(-23,14)]
        u=(-32,0)
        for _ in range(k): t=[(-y,x) for x,y in t]; u=(-u[1],u[0])
        if LN.distance(Point(c[0]+u[0],c[1]+u[1]))<1: g=g.union(Polygon([(c[0]+x,c[1]+y) for x,y in t]))
    return g
pre=None
for k in range(4):
    g=unary_union([cham(rot(c,k)) for c in CH]+[way(R(w,k)) for w in WY])
    if k==3: g=g.union(cham((352,864))).union(way([(352,864),(452,864)]))
    g=g.difference(halls)
    if pre is not None: g=g.difference(pre)
    g=unary_union([p for p in getattr(g,'geoms',[g]) if p.area>30])
    pre=g if pre is None else pre.union(g)
    A[f'ways-{q[k]}']=g
A['shaft']=unary_union([Polygon(R(PL,k)) for k in range(4)])
sq=box(1048,792,1192,936)
pit=sq.difference(A['shaft'])
holes=[Polygon([(x+a,y+b) for a,b in HO]) for x,y in HOLES]
piers=[Polygon([(c+0,271),(c+14,285),(c,299),(c-14,285)]) for c in (1082,1158)]
P4=[Polygon(R(list(p.exterior.coords)[:-1],k)) for p in piers for k in range(4)]
full=unary_union(list(A.values()))
exitline=LineString([(1804,856),(1804,872)])
edge=full.boundary.difference(exitline.buffer(.01,cap_style=2)).difference(pit.boundary.buffer(.01))
f=lambda v:str(int(round(v)))
def d(cs,close=False):
    o=[]
    for c in cs:
        t=f(c[0])+','+f(c[1])
        if not o or o[-1]!=t:o.append(t)
    if close and o[0]==o[-1]:o.pop()
    return 'M'+' L'.join(o)+(' Z' if close else '')
def clean(cs):  # drop collinear points
    cs=[(round(x),round(y)) for x,y in cs]; o=[cs[0]]
    for i in range(1,len(cs)-1):
        a,b,c=o[-1],cs[i],cs[i+1]
        if b!=a and (b[0]-a[0])*(c[1]-b[1])!=(b[1]-a[1])*(c[0]-b[0]): o.append(b)
    return o+[cs[-1]]
def poly(g):
    s=''
    for p in getattr(g,'geoms',[g]):
        s+=' '.join(d(clean(list(r.coords)),True) for r in [p.exterior,*p.interiors])+' '
    return s.strip()
n=[0]
def wall(D,c='rm-s-wall_built',pre='wall',x=''):
    n[0]+=1; return f'<path id="{pre}-{n[0]}" class="{c}" data-layer="walls"{x} d="{D}"/>'
out=[];fn=0
for a,g in A.items():
    fl=g
    for h in holes+P4: fl=fl.difference(h)
    fn+=1; L=[f'<path id="floor-{fn}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{poly(fl)}"/>']
    if a!='shaft':
        e=edge.intersection(g.boundary.buffer(.02))
        e=[s for s in getattr(e,'geoms',[e]) if s.geom_type=='LineString' and s.length>.5]
        m=linemerge(e)
        for s in getattr(m,'geoms',[m]):
            c=clean(list(s.coords)); 
            if len(c)<2 or c[0]==c[-1] and len(c)<4: continue
            L.append(wall(d(c,c[0]==c[-1])))
    for h in holes:
        if g.contains(h.centroid): L.append(wall(poly(h),'rm-s-wall',x=' data-hole="1"'))
    for h in P4:
        if g.contains(h.centroid): L.append(wall(poly(h)))
    if a=='shaft': L.append(wall(poly(pit),x=' data-pit="1"'))
    for k in range(4):
        def led(ps): L.append(wall(d(R(ps,k)),pre='ledge'))
        if a==f'large-hall-{side[k]}':
            led([(1082,299),(1050,331)]); led([(1158,299),(1190,331)])
        if a==f'long-hall-{side[k]}':
            led([(1002,538),(1002,572),(986,588)]); led([(1046,538),(1046,572),(1062,588)])
        if a==f'corner-hall-{q[k]}':
            led([(541,358),(541,285),(614,285)])
    name=a.replace('-',' ').capitalize()
    if a=='large-hall-east': L.append('<path id="floor-99" class="rm-f-floor_built" data-layer="context" d="M1804,856 L1838,856 L1838,872 L1804,872 Z"/>')
    out.append(f'<g id="{a}" data-name="{name}">\n'+'\n'.join(L)+'\n</g>')
s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]
open('out/drawing.svg','w').write(s+'\n'+'\n'.join(out)+'\n</svg>\n')
print(n,fn,len(getattr(full,'geoms',[full])))

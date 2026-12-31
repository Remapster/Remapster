import math,re
from shapely.geometry import LineString
S={k:[] for k in('tower-ring','tower-shaft','north-walkway','south-landing','room-427','room-428','side-room')}
n=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
def path(pts,close=False):return 'M'+' L'.join(f'{n(x)},{n(y)}' for x,y in pts)+(' Z' if close else '')
def add(g,id,cls,layer,d):S[g].append(f'<path id="{id}" class="{cls}" data-layer="{layer}" d="{d}"/>')
def stairs(g,id,lines):add(g,id,'rm-s-stair','stairs',' '.join(path(l) for l in lines))
# straight flights: treads from side to side, clear of the side walls
north=[[(988,y),(1060,y)] for y in range(921,1012,6)]
stairs('south-landing','stairs-south',[[(975,y),(1073,y)] for y in range(1433,1524,6)])
U=[(986,444),(986,530),(989,547),(998,563),(1010,574),(1024,578),(1038,574),(1050,563),(1059,547),(1062,530),(1062,444)]
def ux(y):
    c=LineString([(900,y),(1150,y)]).intersection(LineString(U));xs=sorted(p.x for p in c.geoms);return xs[0],xs[-1]
stairs('north-walkway','stairs-north',north)
stairs('room-428','stairs-chamber',[[(ux(y)[0]+2,y),(ux(y)[1]-2,y)] for y in range(446,573,6)])
# curved flight, fanned about the tower's middle
inner=LineString([(973,1583),(911,1575),(858,1553),(810,1523),(766,1486),(729,1443)])
outer=LineString([(1024,1689),(952,1683),(882,1666),(815,1639),(753,1601),(698,1554),(651,1499)])
L=[];a=99.5
while a<143.6:
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a))
    r=LineString([(1024,1228),(1024+600*c,1228+600*s)])
    d1=math.dist((1024,1228),r.intersection(inner).coords[0])+2;d2=math.dist((1024,1228),r.intersection(outer).coords[0])-2
    L.append([(1024+d*c,1228+d*s) for d in(d1,d2)]);a+=.8
stairs('south-landing','stairs-south-west',L)
# twin stairs, balcony, telescope stand
O=[(870,530),(877,566),(886,590),(901,619),(932,649),(962,668),(1004,681)]
I=[(899,530),(904,566),(920,600),(954,633),(1000,658)]
for side,m in(('west',lambda p:p),('east',lambda p:(2048-p[0],p[1]))):
    add('room-428',f'balcony-stairs-{side}','rm-s-decoration','landmarks',path([m(p) for p in O[:1]+I])+' '+path([m(p) for p in O]))
def circ(g,id,x,y,r,cls='rm-f-paper rm-s-building',layer='landmarks'):S[g].append(f'<circle id="{id}" data-layer="{layer}" class="{cls}" cx="{n(x)}" cy="{n(y)}" r="{n(r)}"/>')
circ('room-428','balcony',1024,665,25,'rm-s-building')
circ('room-428','telescope-stand',950,601,17,'rm-s-decoration')
S['room-428'].append('<path id="telescope" class="rm-f-paper rm-s-decoration" data-layer="landmarks" d="M941,606 L952,591 L960,597 L949,612 Z"/>')
add('room-428','chamber-step','rm-s-decoration','decorations','M1075,302 L1075,510')
S['room-428'].append('<path id="folding-screen" class="rm-f-paper rm-s-decoration" data-layer="decorations" d="M1086,320 L1092,320 L1092,434 L1086,434 Z M1086,348 L1092,348 M1086,377 L1092,377 M1086,406 L1092,406"/>')
for k,x in enumerate((992,1061),1):
    circ('room-428',f'urn-{k}',x,318,10,'rm-f-paper rm-s-decoration','decorations');circ('room-428',f'urn-{k}-mouth',x,318,4,'rm-s-decoration','decorations')
# round well
circ('side-room','well',1382,348,29);circ('side-room','well-mouth',1382,348,22,'rm-s-decoration')
# star, from the front
cx,cy,r=724,1229,21
def pol(R,a,cx=cx):return(cx+R*math.sin(math.radians(a)),cy-R*math.cos(math.radians(a)))
star=[];pent=[]
for k in range(5):star+=[pol(r,72*k),pol(r*.55,72*k+36)]
S['tower-ring'].append(f'<path id="statue-star" class="rm-f-paper rm-s-building" data-layer="landmarks" d="{path(star,True)}"/>')
circ('tower-ring','statue-star-eye',cx,cy,4,'rm-s-decoration')
x=1325
half=[(0,-12),(5,-13),(10,-17),(13,-10),(15,-1),(13,8),(8,14),(4,16),(4,10)]
b=[(x+u,1228+v) for u,v in half]+[(x-u,1228+v) for u,v in half[:0:-1]]
S['tower-ring'].append(f'<path id="statue-feather" class="rm-f-paper rm-s-building" data-layer="landmarks" d="{path(b,True)}"/>')
add('tower-ring','statue-feather-lines','rm-s-decoration','landmarks',f'M{x-3},1235 L{x-3},1219 M{x+3},1235 L{x+3},1219 M{x-8},1220 L{x-9},1234 M{x+8},1220 L{x+9},1234')
t=open('out/decor.svg').read()
for g,v in S.items():
    t=re.sub(rf'(<g id="{g}"[^>]*>).*?</g>',lambda m:m[1]+'\n'+'\n'.join(v+['</g>']),t,flags=re.S)
open('out/decor.svg','w').write(t)

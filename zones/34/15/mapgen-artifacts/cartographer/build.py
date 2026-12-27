# Builds out/drawing.svg for 34/15 from the palace's repeated modules (all measured on walkable.geojson).
from shapely.geometry import Polygon, box, LineString
from shapely.ops import unary_union, linemerge
from shapely import set_precision
W=[];X=[]   # floors, extra wall lines
def P(pts,ox,oy,r=0):
    out=[]
    for x,y in pts:
        for _ in range(r%4): x,y=-y,x      # quarter turn clockwise (y south)
        out.append((ox+x,oy+y))
    return out
class A:
    def __init__(s,id,name): s.id,s.name,s.f,s.l,s.pit=id,name,[],[],[]
    def poly(s,pts,ox,oy,r=0): s.f.append(Polygon(P(pts,ox,oy,r)))
    def line(s,pts,ox,oy,r=0): s.l.append(P(pts,ox,oy,r))
CELL=[(-7,-15),(7,-15),(15,-7),(15,7),(7,15),(-7,15),(-15,7),(-15,-7)]
def cell(a,x,y,r=0): a.poly(CELL,x,y)
def rect(a,x0,y0,x1,y1): a.f.append(box(min(x0,x1),min(y0,y1),max(x0,x1),max(y0,y1)))
# alcove: mouth at (0,0), runs north
def alc(e=27,t=32): return [(-5,0),(-10,-5),(-10,-e),(-6,-t),(6,-t),(10,-e),(10,-5),(5,0)]
# way from a door-wide neck at (0,0) north to n px off, 14 px wide
def way(n): return [(-5,0),(-7,-3),(-7,-n),(7,-n),(7,-3),(5,0)]
HALL=[(-64,-18),(-55,-22),(55,-22),(64,-18),(64,18),(55,22),(-55,22),(-64,18)]
def hall(a,x,y,r=0):
    a.poly(HALL,x,y,r)
    for u in(-32,32): a.poly([(u-5,-32),(u+5,-32),(u+5,32),(u-5,32)],x,y,r)
# bay: on the line of the cells at (0,0); its alcove to the north, its bulge to the south
def bay(a,x,y,r,inner):
    a.poly([(-29,-7),(29,-7),(29,14),(21,22),(-21,22),(-29,14)],x,y,r)
    e,t=(25,29) if inner else (27,32)
    a.poly(alc(e,t),x,y,r)
    for s in(-1,1): a.line([(s*5,0),(s*10,-5),(s*10,-7)],x,y,r)
Q=[(4,-14),(7,-17),(11,-17),(17,-11),(17,-7),(14,-4)]
WELL=[]
for k in range(4): WELL+=P(Q,0,0,k)
def block(a,cx,cy,r):
    q=lambda x,y:P([(x,y)],cx,cy,r)[0]
    for u,v in[(-64,-64),(64,-64),(-64,64),(64,64),(0,64)]: cell(a,*q(u,v))
    a.poly([(-19,-29),(19,-29),(29,-19),(29,19),(19,29),(-19,29),(-29,19),(-29,-19)],cx,cy,r)
    for p in([(-50,-71),(50,-71),(50,-57),(-50,-57)],[(-50,57),(50,57),(50,71),(-50,71)],
             [(-71,-50),(-57,-50),(-57,50),(-71,50)],[(57,-50),(71,-50),(71,50),(57,50)],
             [(-7,-43),(7,-43),(7,-28),(-7,-28)],[(-7,28),(7,28),(7,50),(-7,50)]): a.poly(p,cx,cy,r)
    bay(a,*q(0,-64),r,False); bay(a,*q(-64,0),r+1,True); bay(a,*q(64,0),r+3,True)
    a.poly([(-133,-18),(-116,-7),(-116,7),(-133,18),(-151,7),(-151,-7)],cx,cy,r)   # hexagon room
    a.poly([(-117,-7),(-85,-7),(-85,7),(-117,7)],cx,cy,r)
    a.poly([(85,-6),(96,-6),(96,6),(85,6)],cx,cy,r)                                 # dead end with a sham door
    a.pit.append(P(WELL,cx,cy,r))
N=A('north-block','North Block');Wb=A('west-block','West Block');Eb=A('east-block','East Block')
SW=A('south-west-block','South-West Block');SE=A('south-east-block','South-East Block');H=A('halls','Halls')
block(N,1024,576,0);block(Wb,512,960,3);block(Eb,1536,960,1);block(SW,768,1536,2);block(SE,1280,1536,2)
# the ways from the halls to the blocks belong to the halls, up to the block's cell (15 px off its centre)
H.poly(way(145),1024,800,0); H.poly(way(145),736,960,3); H.poly(way(145),1312,960,1)
hall(H,1024,864,1)
for u in(-1,1):                      # everything else is the same west and east of x=1024
    m=lambda x:1024+u*(x-1024)
    west=u==1
    hall(H,m(928),832); hall(H,m(800),960); hall(H,m(832),1120,1); hall(H,m(864),1280)
    rect(H,m(990),827,m(1003),837)                          # between the middle hall and its neighbour
    H.poly(alc(),m(992),896,3 if west else 1)
    for x,y,r in[(768,928,0),(768,992,2),(832,1248,0),(832,1312,2)]: H.poly(alc(),m(x),y,r)
    for x,y in[(896,896),(832,896),(832,1024),(896,1024),(896,1088),(896,1152),(768,1280)]: cell(H,m(x),y)
    H.poly(way(18),m(896),864,2); rect(H,m(846),889,m(882),903); H.poly(way(18),m(832),928,0)
    H.poly(way(18),m(832),992,2); rect(H,m(846),1017,m(882),1031); rect(H,m(889),1038,m(903),1074)
    e=1 if west else 3
    H.poly(way(18),m(864),1088,e); H.poly(way(18),m(864),1152,e)
    H.poly(way(82),m(896),1248,0); H.poly(way(18),m(800),1280,3 if west else 1)
    rect(H,m(761),1294,m(775),1457)
    H.poly(way(32),m(928),1280,e)                           # way to the open end; its last 32 px are context
areas=[N,Wb,Eb,SW,SE,H]
for a in areas:
    f=unary_union([g.buffer(0) for g in a.f])
    a.floor=f
allf=unary_union([a.floor for a in areas]); allf=set_precision(allf,1)
assert allf.geom_type=='Polygon',allf.geom_type
open_=[LineString([(960,1273),(960,1287)]),LineString([(1088,1273),(1088,1287)])]
def d(c,close=False): 
    c=[(round(x),round(y)) for x,y in c]
    return 'M'+' L'.join(f'{x} {y}' for x,y in (c[:-1] if close and c[0]==c[-1] else c))+(' Z' if close else '')
def rings(g):
    g=[g] if g.geom_type=='Polygon' else list(g.geoms)
    return ' '.join(d(r.coords,True) for p in g for r in [p.exterior,*p.interiors])
def lines(g):
    if g.geom_type=='LineString': return [g]
    g=[x for x in g.geoms if x.geom_type=='LineString']; g=linemerge(g)
    return [g] if g.geom_type=='LineString' else list(g.geoms)
from shapely import remove_repeated_points
S=[];n=0;done=None
bound=allf.boundary
for o in open_: bound=bound.difference(o)
for a in areas:
    pits=[Polygon(p) for p in a.pit]
    fl=set_precision(a.floor,1)
    for p in pits: fl=fl.difference(p)
    fl=fl.simplify(0)
    s=[f'<g id="{a.id}" data-name="{a.name}">',f'<path id="floor-{areas.index(a)+1}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{rings(fl)}"/>']
    if a is H:
        s+=[f'<path id="floor-7" class="rm-f-floor_built" data-layer="context" data-covered="no" d="M960 1273 L992 1273 L992 1287 L960 1287 Z"/>',
            f'<path id="floor-8" class="rm-f-floor_built" data-layer="context" data-covered="no" d="M1088 1273 L1056 1273 L1056 1287 L1088 1287 Z"/>']
    w=[l.simplify(0) for l in lines(bound.intersection(a.floor.boundary))]
    for l in w:
        if l.length<.5: continue
        n+=1; c=list(l.coords); s.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{d(c,c[0]==c[-1])}"/>')
    for l in a.l:
        n+=1; s.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" d="{d(l)}"/>')
    for p in a.pit:
        n+=1; s.append(f'<path id="wall-{n}" class="rm-s-wall_built" data-layer="walls" data-pit="1" d="{d(p+p[:1],True)}"/>')
    S+=s+['</g>']
src=open('drawing.svg').read()
open('out/drawing.svg','w').write(src.replace('</svg>','\n'.join(S)+'\n</svg>'))
import json
from shapely.geometry import shape
w=shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])
full=unary_union([allf,box(960,1273,992,1287),box(1056,1273,1088,1287)]+[]).difference(unary_union([Polygon(p) for a in areas for p in a.pit]))
print('walls',n,'IoU',full.intersection(w).area/full.union(w).area)
for nm,g in(('walkable not drawn',w.difference(full.buffer(2.5))),('drawn not walkable',full.difference(w.buffer(2.5)))):
    print(nm,[(round(q.area,1),[round(v) for v in q.bounds]) for q in(getattr(g,'geoms',[g])) if q.area>3])

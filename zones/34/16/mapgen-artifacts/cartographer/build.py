import re
from shapely.geometry import Polygon,LineString,box,MultiLineString
from shapely.ops import unary_union,linemerge
A={}   # area -> polys
EX={}  # area -> extra wall lines
cur=None
def area(n):
    global cur; cur=n; A[n]=[]; EX[n]=[]
R={0:lambda x,y:(x,y),90:lambda x,y:(-y,x),180:lambda x,y:(-x,-y),270:lambda x,y:(y,-x)}  # clockwise on screen
def T(pts,c,r=0,flip=None):
    out=[]
    for x,y in pts:
        if flip: x,y=y,x
        x,y=R[r](x,y); out.append((c[0]+x,c[1]+y))
    return out
def P(pts,c=(0,0),r=0,flip=None): A[cur].append(Polygon(T(pts,c,r,flip)))
def L(pts,c=(0,0),r=0,flip=None): EX[cur].append(T(pts,c,r,flip))
def rect(a,b,c,d): return [(a,b),(c,b),(c,d),(a,d)]
OCT=[(-7,-14),(7,-14),(14,-7),(14,7),(7,14),(-7,14),(-14,7),(-14,-7)]
def octa(*c): P(OCT,c)
def cor(x0,y0,x1,y1,w=7):
    if y0==y1: P(rect(min(x0,x1),y0-w,max(x0,x1),y0+w))
    else: P(rect(x0-w,min(y0,y1),x0+w,max(y0,y1)))
def door(x,y,horiz,w=7):   # horiz: wall runs along x
    for s in(-1,1):
        L([(x+s*w,y),(x+s*5,y)] if horiz else [(x,y+s*w),(x,y+s*5)])
def alcove(c,r,outer=True):
    P([(-4,0),(4,0),(4,-3),(10,-3),(10,-27),(6,-32),(-6,-32),(-10,-27),(-10,-3),(-4,-3)],c,r)
def wing(c,r,outer):       # local: alcove north of the door c, bay south
    P([(-32,-7),(-14,-7),(-10,-3),(10,-3),(14,-7),(32,-7),(32,7),(29,7),(29,16),(22,23),(7,23),(7,32),(-7,32),(-7,23),(-22,23),(-29,16),(-29,7),(-32,7)],c,r)
    P([(-10,-3),(-10,-27),(-6,-32),(6,-32),(10,-27),(10,-3)] if outer else rect(-10,-29,10,-3),c,r)
    for s in(-1,1): L([(s*10,-3),(s*5,0)],c,r)
def tower(name,c,r):       # local as the north tower: link south, warp chamber west
    area(name)
    o=lambda x,y:T([(x,y)],c,r)[0]
    P([(-19,-29),(19,-29),(29,-19),(29,19),(19,29),(-19,29),(-29,19),(-29,-19)],c,r)
    P(rect(-7,-34,7,-28),c,r); P(rect(-7,28,7,52),c,r)
    for x,y in((-64,-64),(64,-64),(-64,64),(64,64),(0,64)): P(OCT,o(x,y))
    for q in(rect(-52,-71,-30,-57),rect(30,-71,52,-57),rect(-71,-52,-57,-30),rect(-71,30,-57,52),rect(57,-52,71,-30),rect(57,30,71,52),rect(-52,57,-12,71),rect(12,57,52,71)): P(q,c,r)
    wing(o(0,-64),r,True)
    wing(o(-64,0),(r+90)%360,False)
    wing(o(64,0),(r+270)%360,False)
    P(rect(-120,-7,-94,7),c,r)
    P([(-151,-9),(-134,-18),(-118,-9),(-118,9),(-134,18),(-151,9)],c,r)
def hall(c,vert=False):
    P([(-64,-19),(-58,-19),(-54,-23),(54,-23),(58,-19),(64,-19),(64,19),(58,19),(54,23),(-54,23),(-58,19),(-64,19)],c,0,vert)
def stub(x,y,dx,dy,n=9):   # from the hall's long side at (x,y) outward
    P(rect(min(x-4*abs(dy),x+dx*n),min(y-4*abs(dx),y+dy*n),max(x+4*abs(dy),x+dx*n),max(y+4*abs(dx),y+dy*n)))
CELL=[(-5,-9),(5,-9),(9,-5),(9,5),(5,9),(-5,9),(-9,5),(-9,-5)]
def tee(c,r,flip=None,cell=True,arms=(1,1)):
    P([(-32,-7),(-7,-7),(-7,-32),(7,-32),(7,-7),(32,-7),(32,7),(26,7),(26,19),(19,26),(7,26),(7,32),(-7,32),(-7,26),(-19,26),(-26,19),(-26,7),(-32,7)],c,r,flip)
    for s in(-1,1): L([(s*7,7),(s*7,26)],c,r,flip)
    if cell:
        P([(x-19,y-19) for x,y in CELL],c,r,flip)
        P(rect(-11,-23,-6,-15),c,r,flip); P(rect(-23,-11,-15,-6),c,r,flip)
def ell(c,r):
    P([(-7,-32),(7,-32),(7,-9),(9,-7),(32,-7),(32,7),(22,7),(22,26),(19,29),(-19,29),(-29,19),(-29,-19),(-26,-22),(-7,-22)],c,r)
    P([(x+20,y-19) for x,y in CELL],c,r)
    P(rect(6,-23,12,-15),c,r); P(rect(16,-11,24,-6),c,r)
    L([(-16,-22),(-16,-12)],c,r); L([(-7,-12),(-7,1),(-1,7),(12,7)],c,r); L([(12,16),(22,16)],c,r)

tower('north-tower',(1024,576),0)
tower('west-tower',(512,960),270)
tower('east-tower',(1536,960),90)
tower('southwest-tower',(768,1536),180)
tower('southeast-tower',(1280,1536),180)

area('north-halls')
cor(1024,653,1024,801)
hall((1024,864),True)
for s in(-1,1):
    X=lambda x:1024+s*x
    stub(X(23),832,s,0); stub(X(23),896,s,0)
    hall((X(96),832))
    stub(X(64),809,0,-1); stub(X(128),809,0,-1); stub(X(64),855,0,1); stub(X(128),855,0,1)
    cor(X(128),864,X(128),884); octa(X(128),896); cor(X(140),896,X(180),896); octa(X(192),896)
    cor(X(192),908,X(192),928)
area('west-hall'); 
cor(588,960,737,960); hall((800,960)); stub(768,937,0,-1); stub(832,937,0,-1); stub(768,983,0,1); stub(832,983,0,1); alcove((832,992),180)
area('east-hall')
cor(1460,960,1311,960); hall((1248,960)); stub(1280,937,0,-1); stub(1216,937,0,-1); stub(1280,983,0,1); stub(1216,983,0,1); alcove((1216,992),180)
door(1312,960,False)
area('west-chambers')
tee((768,1024),0); ell((768,1088),0); cor(798,1088,820,1088); octa(832,1088); cor(832,1100,832,1121); ell((832,1152),0); tee((896,1152),90)
cor(896,1183,896,1248)
area('east-chambers')
tee((1280,1024),0); ell((1280,1088),270); cor(1250,1088,1228,1088); octa(1216,1088); cor(1216,1100,1216,1121); ell((1216,1152),270); tee((1152,1152),0,True)
cor(1152,1183,1152,1248)
area('central-corridor')
cor(1024,927,1024,993)
h=[(13,-32),(13,-26),(19,-19),(19,-15),(15,-12),(15,-9),(20,-5),(20,5),(15,9),(15,12),(19,15),(19,19),(13,26),(13,32)]
P(h+[(-x,y) for x,y in h[::-1]],(1024,1024)); cor(1024,1055,1024,1146); door(1024,1056,True); door(1024,928,True)
area('southwest-hall')
hall((864,1280)); stub(832,1257,0,-1); stub(896,1257,0,-1); stub(832,1303,0,1); stub(896,1303,0,1); alcove((832,1248),0)
cor(780,1280,801,1280); octa(768,1280); cor(768,1292,768,1460); door(800,1280,False); door(928,1280,False)
area('southeast-hall')
hall((1184,1280)); stub(1216,1257,0,-1); stub(1152,1257,0,-1); stub(1216,1303,0,1); stub(1152,1303,0,1); alcove((1216,1248),0)
cor(1268,1280,1247,1280); octa(1280,1280); cor(1280,1292,1280,1460); door(1120,1280,False)
area('south-entrance')
for s in(-1,1):
    X=lambda x:1024+s*x
    cor(X(97),1280,X(76),1280); octa(X(64),1280); cor(X(64),1292,X(64),1332); octa(X(64),1344); cor(X(52),1344,X(31),1344)
    octa(X(64),1408); cor(X(52),1408,X(29),1408)
    P([(x+s*20,y) for x,y in CELL],(1024,1388)); P(rect(min(s*6,s*12),-5,max(s*6,s*12),5),(1024,1388))
tee((1024,1344),0,cell=False)
P(rect(-7,1375,7,1397),(1024,0)); P(rect(-5,1396,5,1405),(1024,0))
P([(995,1401),(1008,1401),(1011,1404),(1037,1404),(1040,1401),(1053,1401),(1053,1430),(1046,1437),(1002,1437),(995,1430)])
BALC=[(1011,1404),(1037,1404),(1037,1415),(1031,1421),(1017,1421),(1011,1415)]
UNDER=[(1014,1404),(1014,1418),(1034,1418),(1034,1404)]
L([(1011,1404),(1011,1415),(1017,1421),(1031,1421),(1037,1415),(1037,1404)])
# doors in corridors
cur='east-tower'; door(1472,992,True)

names={k:' '.join(w.capitalize() for w in k.split('-')) for k in A}
fl={}; done=None
for k,v in A.items():
    u=unary_union(v)
    if done is not None: u=u.difference(done)
    fl[k]=u; done=u if done is None else done.union(u)
allu=unary_union([p for v in A.values() for p in v])
def ln(c,close): 
    c=[(round(x),round(y)) for x,y in c]
    o=[c[0]]
    for p in c[1:]:
        if p!=o[-1]:o.append(p)
    return 'M'+' L'.join(f'{x},{y}' for x,y in (o[:-1] if close else o))+(' Z' if close else '')
def polys(g): return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>3]
def fd(p): return ' '.join(ln(r.simplify(0).coords,True) for r in [p.exterior,*p.interiors])
n={'floor':0,'wall':0}
def ID(k): n[k]+=1; return f'{k}-{n[k]}'
head=open('drawing.svg').read().split('</svg>')[0]
out=[head.rstrip()]
rest=allu.boundary
for k in A:
    out.append(f'<g id="{k}" data-name="{names[k]}">')
    f=fl[k]
    if k=='south-entrance': f=f.difference(Polygon(UNDER))
    for p in polys(f): out.append(f'<path id="{ID("floor")}" class="rm-f-floor_built" data-layer="floor-L0" d="{fd(p)}"/>')
    if k=='south-entrance': out.append(f'<path id="{ID("floor")}" class="rm-f-floor_built" data-layer="floor-L1" d="{ln(BALC+BALC[:1],True)}"/>')
    w=rest.intersection(fl[k].buffer(.05)); rest=rest.difference(fl[k].buffer(.05))
    w=linemerge([g for g in w.geoms if g.geom_type=='LineString'and g.length>.3]) if hasattr(w,'geoms') else w
    for g in (w.geoms if hasattr(w,'geoms') else [w]):
        cl=g.is_ring; g=g.simplify(.2)
        c=list(g.coords)
        if cl and len(c)>3:   # begin at a real corner
            (ax,ay),(bx,by),(dx,dy)=c[-2],c[0],c[1]
            if abs((bx-ax)*(dy-by)-(by-ay)*(dx-bx))<.5: c=c[1:-1]+[c[1]]
        out.append(f'<path id="{ID("wall")}" class="rm-s-wall_built" data-layer="walls" d="{ln(c,cl)}"/>')
    for e in EX[k]: out.append(f'<path id="{ID("wall")}" class="rm-s-wall_built" data-layer="walls" d="{ln(e,False)}"/>')
    out.append('</g>')
open('out/drawing.svg','w').write('\n'.join(out)+'\n</svg>\n')
print(n,rest.length, 'parts',len(polys(allu)))
g=__import__('json').load(open('walkable.geojson'))['features']
W=unary_union([Polygon(f['geometry']['coordinates'][0],f['geometry']['coordinates'][1:]).buffer(0) for f in g])
for nm,d in(('walkable not drawn',W.difference(allu.buffer(1.6))),('drawn not walkable',allu.difference(W.buffer(1.6)))):
    print(nm,[(round(p.area),[round(v) for v in p.bounds]) for p in polys(d) if p.area>6])

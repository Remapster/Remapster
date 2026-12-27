"""Draws out/drawing.svg from the room types of the Garden, each measured once and set at its places."""
import re, math
from collections import defaultdict
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
from shapely import set_precision

areas = {}
class A:
    def __init__(s, id, name): s.id, s.name = id, name; s.cells=[]; s.gaps=[]; s.ledges=[]; s.pits=[]; s.late=[]; s.hidden=[]; s.bridges=[]; areas[id]=s

def xf(kind, cx, cy):
    f = {'n':lambda x,y:(x,y),'fx':lambda x,y:(-x,y),'fy':lambda x,y:(x,-y),'fxy':lambda x,y:(-x,-y),
         'r':lambda x,y:(-y,x),           # +y goes to -x
         'rfx':lambda x,y:(y,x),          # +y goes to +x
         'l':lambda x,y:(y,-x),           # +x goes to -y
         }[kind]
    return lambda pts:[(f(x,y)[0]+cx, f(x,y)[1]+cy) for x,y in pts]
def R(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
U = lambda t,*ps: unary_union([Polygon(t(p)) for p in ps])

# alcove at +x,-y of a crossing, with its two doorways
ALC=[(24,-6),(24,-8),(29,-13),(29,-29),(13,-29),(8,-24),(6,-24),(6,-15),(11,-15),(15,-11),(15,-6)]
neg=lambda ps:[(-x,y) for x,y in ps]
def corner(t):          # walled block to +x,-y; ways out at -x and +y
    c=U(t,[(-22,-26),(-19,-29),(19,-29),(29,-19),(29,19),(26,22),(-6,22),(-6,6),(-22,6)],R(-32,-6,0,6),R(-6,0,6,32),
        [(-x,-y) for x,y in ALC])
    return c,[t([(-22,-16),(-12,-16)]),t([(-12,-6),(0,-6),(6,0),(6,12)]),t([(16,22),(16,12)])]
def cross(t):           # hall with a ramp to +y, alcoves on the -y side
    c=U(t,R(-32,-6,32,6),R(-6,-32,6,0),[(-26,0),(-26,19),(-19,26),(19,26),(26,19),(26,0)],R(-7,19,7,32),ALC,neg(ALC))
    return c,[t([(-7,7),(-7,26)]),t([(7,7),(7,26)])]
OCT=[(-14,-6),(-6,-14),(6,-14),(14,-6),(14,6),(6,14),(-6,14),(-14,6)]
RING=[(-29,-19),(-19,-29),(19,-29),(29,-19),(29,19),(19,29),(-19,29),(-29,19)]
WELL=[(-13,-18),(-6,-18),(-4,-14),(4,-14),(6,-18),(13,-18),(18,-13),(18,-6),(14,-4),(14,4),(18,6),(18,13),(13,18),(6,18),(4,14),(-4,14),(-6,18),(-13,18),(-18,13),(-18,6),(-14,4),(-14,-4),(-18,-6),(-18,-13)]
# the shaft of the main building: ramp from the south rim up to a round platform
WELL_RAMP=WELL[:WELL.index((4,14))+1]+[(4,5),(6,3),(6,-3),(3,-6),(-3,-6),(-6,-3),(-6,3),(-4,5)]+WELL[WELL.index((-4,14)):]
def tee(t,w=9):             # hall of a tower, its way out to +x
    return U(t,[(-9,-29),(16,-29),(23,-22),(23,22),(16,29),(-9,29),(-9,w+6),(-4,w),(1,w),(1,-w),(-4,-w),(-9,-w-6)],
             R(-6,-32,6,-29),R(-6,29,6,32),R(23,-6,32,6))
HEX=[(50,-6),(69,-18),(87,-8),(87,8),(69,18),(50,6)]
def gallery(a,t,hall_side=False):       # outer room, its platform and alcoves 6 yalms up to +x
    a.cells.append(U(t,[(7,-29),(-22,-29),(-29,-22),(-29,22),(-22,29),(7,29)],R(-6,-32,7,-29),R(-6,29,7,32)))
    a.cells.append(U(t,R(7,-7,38,7)))
    a.gaps.append(t([(-6,-32),(7,-32)]))
    if not hall_side: a.gaps.append(t([(-6,32),(7,32)]))
    for s in (1,-1):
        a.cells.append(U(t,[(x,s*y) for x,y in R(7,7,28,29)]))
        a.gaps.append(t([(15,s*7),(24,s*7)]))
    a.gaps.append(t([(7,-5),(7,5)]))
    a.ledges.append(t([(7,-13),(-8,-13),(-13,-8),(-13,8),(-8,13),(7,13)]))
def split(a,cx,cy):     # hall on two storeys, the same turned half round
    t=xf('n',cx,cy)
    c=U(t,[(-26,-22),(-20,-28),(20,-28),(26,-22),(26,22),(20,28),(-20,28),(-26,22)],R(-6,-32,6,-28),R(-6,28,6,32))
    for p in ([(-15,-28),(-15,13)],[(-6,-13),(-6,-7),(6,-7),(6,-28)]):
        a.ledges += [t(p), t([(-x,-y) for x,y in p])]
    return c
def side(a,m,t):        # cell plus its ledges
    c,l=m(t); a.cells.append(c); a.ledges+=l

# --- the towers: north one, turned to the others
def tower(id,name,cx,cy,turn):
    a=A(id,name); w=xf(turn,cx,cy)
    def at(kind,x,y): f=xf(kind,x,y); return lambda p:w(f(p))
    whole=[]
    for k,x,y in (('n',64,-64),('fx',-64,-64),('fy',64,64),('fxy',-64,64)):
        c,l=corner(at(k,x,y)); whole.append(c); a.ledges+=l
    whole+=[tee(at('n',64,0)),tee(at('fx',-64,0)),tee(at('l',0,64),10),
            U(at('n',64,0),R(32,-6,50,6),HEX),U(at('fx',-64,0),R(32,-6,50,6),HEX),
            U(w,[(x,y-64) for x,y in OCT],R(-32,-70,32,-58),R(-6,-50,6,-29),R(-6,29,6,32),RING)]
    a.cells.append(unary_union(whole))
    for k,x in (('n',64),('fx',-64)):
        for y in (-4,4): a.late.append(at(k,x,0)([(59,y),(65,y)]))   # sides of the ramp to the ring
    a.cells.append(U(w,R(-10,63,10,94)))
    a.gaps.append(w([(-5,63),(5,63)]))
    a.pits.append(w(WELL))
tower('north-tower','North tower',1024,576,'n')
tower('west-tower','West tower',512,960,'l')
tower('east-tower','East tower',1536,960,'r')
tower('southwest-tower','Southwest tower',768,1536,'fy')
tower('southeast-tower','Southeast tower',1280,1536,'fy')

# --- the main building
m=A('main-building','Main building')
def hall(y0,s):         # long hall, y0 its middle, s the side of its lobby
    t=xf('n',1024,y0)
    m.cells.append(U(t,[(-20,-64),(20,-64),(23,-58),(23,58),(20,64),(-20,64),(-23,58),(-23,-58)],
        R(-32,-36,-23,-28),R(23,-36,32,-28),R(-32,28,-23,36),R(23,28,32,36)))
    m.cells.append(U(t,[(x,s*y) for x,y in R(-10,64,10,94)]))
    m.gaps.append(t([(-5,s*64),(5,s*64)])); m.pits.append(t(R(-9,-49,9,49)))
hall(928,-1); hall(1248,1)
n=xf('n',0,0)
m.cells.append(U(n,[(1011,992),(1037,992),(1037,999),(1043,1005),(1043,1043),(1037,1050),(1037,1056),(1011,1056),(1011,1050),(1005,1043),(1005,1005),(1011,999)]))
m.gaps+=[[(1019,992),(1029,992)],[(1019,1056),(1029,1056)]]
ring=U(xf('n',1024,1088),RING[:1]+[(-19,-32),(19,-32)]+RING[3:],R(-6,29,6,32))
m.pits.append(xf('n',1024,1088)(WELL_RAMP))
m.cells.append(unary_union([ring,split(m,1024,1152)]))
m.gaps.append([(1019,1184),(1029,1184)])
for sx,fx in ((-1,False),(1,True)):
    X=lambda x:1024+sx*(1024-x)
    def at(kind,x,y):
        f=xf(kind,x,y); return lambda p:[(X(px),py) for px,py in f(p)]
    F=at('n',0,0)
    whole=[]
    def add(c):
        whole.append(c[0]); m.ledges.extend(c[1])
    add(corner(at('fx',960,896))); add(cross(at('n',960,960))); add(cross(at('fy',960,1024)))
    add(cross(at('n',960,1216))); add(cross(at('r',896,1088)))
    # octagons and the ways between them
    whole.append(U(at('n',960,1088),OCT,R(-32,-6,0,6),R(-6,-32,6,0),R(-6,0,6,64)))
    whole.append(U(at('n',960,1152),OCT,R(-6,-14,6,32)))
    # corner plazas
    whole.append(U(F,[(829,963),(835,957),(845,957),(848,960),(877,960),(877,948),(884,941),(912,941),(912,954),(928,954),(928,966),(912,966),(912,979),(896,979),(896,1005),(912,1005),(912,1018),(928,1018),(928,1030),(912,1030),(912,1043),(883,1043),(877,1037),(877,1024),(851,1024),(851,1040),(839,1040),(839,1056),(826,1056),(826,1040),(813,1040),(813,1011),(820,1004),(832,1004),(832,977),(829,974)]))
    whole.append(U(F,[(813,1200),(826,1200),(826,1184),(839,1184),(839,1200),(851,1200),(851,1216),(877,1216),(877,1200),(890,1200),(890,1184),(902,1184),(902,1200),(915,1200),(915,1229),(909,1235),(896,1235),(896,1261),(912,1261),(912,1273),(928,1273),(928,1286),(912,1286),(912,1299),(884,1299),(877,1292),(877,1280),(848,1280),(845,1283),(836,1283),(829,1276),(829,1266),(832,1263),(832,1235),(820,1235),(813,1229)]))
    m.ledges+=[F(p) for p in ([(893,941),(893,961)],[(902,956),(902,979)],[(893,1043),(893,1023)],[(902,1028),(902,1005)],
        [(813,1020),(834,1020)],[(828,1030),(851,1030)],
        [(813,1220),(834,1220)],[(828,1210),(851,1210)],[(915,1220),(894,1220)],[(900,1210),(877,1210)],
        [(893,1299),(893,1279)],[(902,1261),(902,1284)])]
    whole.append(split_c:=split(m,X(896),1152))
    m.cells.append(unary_union(whole))
    # the upper way: gallery corridors and the bridge
    m.cells.append(U(F,R(922,1146,946,1158))); m.cells.append(U(F,R(974,1146,998,1158)))
    m.gaps+=[F([(922,1147),(922,1157)]),F([(998,1147),(998,1157)])]
    m.gaps+=[F([(946,1148),(946,1156)]),F([(974,1148),(974,1156)])]
    m.hidden+=[F([(946,1148),(946,1156)]),F([(974,1148),(974,1156)])]
    m.bridges.append(F(R(946,1148,974,1156)))
    gallery(m,at('n',832,1088)); gallery(m,at('n',832,1152)); gallery(m,at('l',960,1280),True)
    # the galleries end in the ramp halls, the split halls and the long halls
    m.gaps+=[F([(864,1081),(864,1095)]),F([(870,1081),(870,1095)]),F([(870,1145),(870,1159)]),F([(953,1242),(967,1242)]),F([(953,1248),(967,1248)])]
    m.gaps+=[F([(992,y-4),(992,y+4)]) for y in (896,960,1216,1280)]

# ---- lines
def lines_of(cells,gaps):
    cells=[set_precision(c,1) for c in cells]
    segs=unary_union([g for c in cells for g in ([c.exterior]+list(c.interiors) if c.geom_type=='Polygon' else [r for p in c.geoms for r in [p.exterior]+list(p.interiors)])])
    shared=None
    # a border between two cells that overlap in a line is one line; cut the doorways
    cut=unary_union([LineString(g).buffer(.4,cap_style='flat') for g in gaps]) if gaps else Polygon()
    segs=segs.difference(cut)
    return segs
def chains(geom):
    E=set()
    for l in (geom.geoms if hasattr(geom,'geoms') else [geom]):
        c=[(round(x),round(y)) for x,y in l.coords]
        for a,b in zip(c,c[1:]):
            if a!=b: E.add((min(a,b),max(a,b)))
    inc=defaultdict(list)
    for e in E:
        for p in e: inc[p].append(e)
    pair={}
    ang=lambda e,p:(lambda q:math.atan2(q[1]-p[1],q[0]-p[0]))(e[1] if e[0]==p else e[0])
    for p,es in inc.items():
        es=sorted(es)
        if len(es)==2: pair[p,es[0]]=es[1]; pair[p,es[1]]=es[0]
        elif len(es)>2:
            left=es[:]
            for a in es:
                for b in es:
                    if a<b and a in left and b in left and abs(math.cos(ang(a,p)-ang(b,p))+1)<.001:
                        pair[p,a]=b; pair[p,b]=a; left.remove(a); left.remove(b)
    seen=set(); out=[]
    def walk(e,p):
        pts=[]; 
        while e and e not in seen:
            seen.add(e); pts.append(p); q=e[1] if e[0]==p else e[0]; last=q; e=pair.get((q,e)); p=q
        return pts+[p]
    for e in sorted(E):
        for p in e:
            if (p,e) not in pair and e not in seen: out.append(walk(e,p))
    for e in sorted(E):
        if e not in seen: out.append(walk(e,e[0]))
    res=[]
    for c in out:
        closed=c[0]==c[-1]
        k=[c[0]]
        for a,b,d in zip(c,c[1:],c[2:]):
            if abs((b[0]-a[0])*(d[1]-b[1])-(b[1]-a[1])*(d[0]-b[0]))>0: k.append(b)
        k.append(c[-1]); res.append(k)
    return res
def d(p,close=False):
    p=[(round(x),round(y)) for x,y in p]
    if p[0]==p[-1] and len(p)>2: p=p[:-1]; close=True
    return 'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if close else '')
def build():
    out=[]; late=[]; k=defaultdict(int)
    def nid(kind): k[kind]+=1; return f'{kind}-{k[kind]}'
    for a in areas.values():
        o=[f'<g id="{a.id}" data-name="{a.name}">']
        fl=unary_union([set_precision(c,1) for c in a.cells])
        fl=fl.difference(unary_union([Polygon(p) for p in a.pits]))
        for g in (fl.geoms if fl.geom_type=='MultiPolygon' else [fl]):
            o.append(f'<path id="{nid("floor")}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="'+' '.join(d(list(r.coords)) for r in [g.exterior]+list(g.interiors))+'"/>')
        for b in a.bridges: o.append(f'<path id="{nid("floor")}" class="rm-f-floor_built" data-layer="floor-L1" d="{d(b,True)}"/>')
        for h in a.hidden: o.append(f'<path id="{nid("wall")}" class="rm-s-wall_built" data-layer="walls-hidden" d="{d(h)}"/>')
        for c in sorted(chains(lines_of(a.cells,a.gaps)),key=lambda c:(c[0][1],c[0][0])): o.append(f'<path id="{nid("wall")}" class="rm-s-wall_built" data-layer="walls" d="{d(c)}"/>')
        for b in a.bridges:
            for y in (b[0][1],b[2][1]): o.append(f'<path id="{nid("wall")}" class="rm-s-wall_built" data-layer="walls" d="{d([(min(p[0] for p in b),y),(max(p[0] for p in b),y)])}"/>')
        for l in a.ledges: o.append(f'<path id="{nid("ledge")}" class="rm-s-wall_built" data-layer="walls" d="{d(l)}"/>')
        for p in a.pits: o.append(f'<path id="{nid("wall")}" class="rm-s-wall_built" data-layer="walls" data-pit="1" d="{d(p,True)}"/>')
        late.append((a,o)); out.append(o)
    for a,o in late:        # numbered last, so that the other ids stay
        for l in a.late: o.append(f'<path id="{nid("ledge")}" class="rm-s-wall_built" data-layer="walls" d="{d(l)}"/>')
    out=['\n'.join(o)+'\n</g>' for o in out]
    s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n</svg>\n'
    open('out/drawing.svg','w').write(s.replace('</svg>','\n'.join(out)+'\n</svg>'))
    print({x:v for x,v in k.items()})
build()

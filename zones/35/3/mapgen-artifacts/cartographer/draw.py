"""Draws 35/3: one quarter of a wing, mirrored to a wing, set in five places; and the middle building."""
import re, sys
from shapely.geometry import Polygon, LineString, MultiPolygon, Point
from shapely.ops import unary_union, linemerge
from lxml import etree
HIDDEN = '--hidden' in sys.argv

def merge(lines):
    segs=set()
    for l in lines:
        for a,b in zip(l,l[1:]):
            if a!=b: segs.add((min(a,b),max(a,b)))
    # drop a segment lying on others: split all at shared points first
    pts={p for s in segs for p in s}
    out=set()
    for a,b in segs:
        L=LineString([a,b]); on=sorted((p for p in pts if L.distance(Point(p))<1e-9), key=lambda p:L.project(Point(p)))
        for p,q in zip(on,on[1:]): out.add((min(p,q),max(p,q)))
    m=linemerge([LineString(s) for s in out])
    ls=list(m.geoms) if m.geom_type=='MultiLineString' else [m]
    return [clean([tuple(map(int,p)) for p in l.coords]) for l in ls]
def clean(p):
    closed=p[0]==p[-1]
    r=p[:]; i=1
    while i<len(r)-1:
        (a,b),(c,d),(e,f)=r[i-1:i+2]
        if (c-a)*(f-d)==(d-b)*(e-c): r.pop(i)
        else: i+=1
    if closed and len(r)>3:
        (a,b),(c,d),(e,f)=r[-2],r[0],r[1]
        if (c-a)*(f-d)==(d-b)*(e-c): r=r[1:-1]; r.append(r[0])
    return r
def mir(s,mx,my): return [(2048-x if mx else x, 1152-y if my else y) for x,y in s]
def four(ls): return [mir(l,a,b) for l in ls for a in (0,1) for b in (0,1)]

RING=[(993,557),(1005,545),(1043,545),(1055,557),(1055,595),(1043,607),(1005,607),(993,595)]
q=[(1007,569),(1007,564),(1012,559),(1017,559),(1020,562)]
SHAFT=q+[(2048-x,y) for x,y in q[::-1]]+[(2048-x,1152-y) for x,y in q]+[(x,1152-y) for x,y in q[::-1]]
# the notch on each side is 3 px deep: (1007,569)-(1010,572)
def shaft():
    s=[]
    q=[(1010,572),(1007,569),(1007,564),(1012,559),(1017,559),(1020,562)]
    s+=q+[(2048-x,y) for x,y in q[::-1]]+[(2048-x,1152-y) for x,y in q]+[(x,1152-y) for x,y in q[::-1]]
    return s
SHAFT=shaft()
Q=[ # walls of the north-west quarter of the north wing
 [(956,527),(953,527),(945,519),(945,505),(953,497),(967,497),(975,505),(975,508)],   # corner room
 [(964,527),(967,527),(975,519),(975,516)],
 [(975,505),(993,505)],[(975,519),(993,519)],                                        # corridor to the hall
 [(953,527),(953,544)],[(967,527),(967,544)],                                        # corridor to the chamber
 [(953,544),(956,544)],[(967,544),(964,544)],
 [(993,508),(993,490),(1001,482),(1024,482)],[(993,516),(993,519),(1011,519)],        # hall
 [(1011,519),(1020,519)],[(1011,519),(1011,503),(1015,499),(1024,499)],               # balcony
 [(1015,519),(1015,528)],[(1015,536),(1015,545)],[(1015,525),(1000,525),(996,529),(996,535),(1000,539),(1015,539)], # small rooms
 [(1020,545),(1005,545),(993,557),(993,572)],                                         # ring
 [(966,569),(993,569)],[(986,569),(986,557),(979,550),(967,550),(967,544)],           # ramp and chamber
 [(953,544),(953,553)],[(953,548),(935,548),(931,552),(931,565),(935,569),(937,569)],            # small room at the side
 [(953,561),(953,569),(945,569)],[(937,569),(909,569),(891,558),(873,569),(873,576)],           # way to the wing tip
 [(928,569),(928,572)],
]
C=[ # floor cells of the quarter
 [(945,505),(953,497),(967,497),(975,505),(975,519),(967,527),(953,527),(945,519)],
 [(975,505),(993,505),(993,519),(975,519)],[(953,527),(967,527),(967,544),(953,544)],
 [(953,544),(967,544),(967,550),(979,550),(986,557),(986,576),(937,576),(937,569),(953,569)],
 [(953,548),(935,548),(931,552),(931,565),(935,569),(937,569),(953,569)],
 [(986,569),(993,569),(993,576),(986,576)],
 [(937,569),(909,569),(891,558),(873,569),(873,576),(937,576)],
 [(1015,519),(1024,519),(1024,545),(1015,545)],
 [(1015,525),(1000,525),(996,529),(996,535),(1000,539),(1015,539)],
]
HALLF=[(993,490),(1001,482),(1024,482),(1024,502),(1014,502),(1014,516),(1011,519),(993,519)]
HID=[(1011,519),(1014,516),(1014,502),(1024,502)]
BAL=[(1011,519),(1011,503),(1015,499),(1033,499),(1037,503),(1037,519)]

wing_walls=merge(four(Q))
wing_floor=unary_union([Polygon(c) for c in four(C+[HALLF])]+[Polygon(RING)]).difference(Polygon(SHAFT))
def rot(cx,cy,t):
    if t: return lambda p:(cx-(p[1]-576),cy+(p[0]-1024))
    return lambda p:(cx+p[0]-1024,cy+p[1]-576)

trace=[]
for e in etree.parse('walls.svg').getroot().iter():
    i=e.get('id') or ''
    if not i.startswith('wall-t'): continue
    if e.get('d'): p=[tuple(map(float,m)) for m in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',e.get('d'))]; z='Z' in e.get('d').upper()
    else: p=[tuple(map(float,m)) for m in re.findall(r'(-?[\d.]+)[ ,](-?[\d.]+)',e.get('points',''))]; z=e.tag.endswith('polygon')
    if z: p.append(p[0])
    if len(p)>1: trace.append((i,LineString(p)))
used=set(); n=[0]
def ident(p):
    L=LineString(p); best=(0,None)
    for i,t in trace:
        if i in used or t.distance(L)>4: continue
        o=t.intersection(L.buffer(4)).length
        if o>.5*t.length and L.intersection(t.buffer(3)).length>.6*L.length and o>best[0]: best=(o,i)
    if best[1]: used.add(best[1]); return best[1]
    n[0]+=1; return f'wall-{n[0]}'
def ring_d(r):
    r=clean([(int(round(x)),int(round(y))) for x,y in r]); return 'M'+' L'.join(f'{x},{y}' for x,y in r[:-1])+' Z'
def poly_d(g):
    gs=g.geoms if g.geom_type=='MultiPolygon' else [g]
    return ' '.join(ring_d(list(r.coords)) for p in gs for r in [p.exterior,*p.interiors])
fl=[0]
def floor(g,l):
    fl[0]+=1; return f'  <path id="floor-{fl[0]}" data-layer="floor-{l}" class="rm-f-floor_built" fill-rule="evenodd" d="{poly_d(g)}"/>'
def is_ledge(w):
    # the balcony's rim, and the side of the ramp beside the chamber's floor (north wing's px)
    x=[p[0] for p in w]; y=[p[1] for p in w]
    rim=min(x)==1011 and max(x)==1037 and max(y)-min(y)==20
    ramp=len(w)==2 and y[0]==y[1] and y[0] in (569,583) and set(x) in ({966,986},{1062,1082})
    return rim or ramp
def wall(p,layer='walls',extra='',ledge=False):
    d='M'+' L'.join(f'{x},{y}' for x,y in (p[:-1] if p[0]==p[-1] else p))+(' Z' if p[0]==p[-1] else '')
    return f'  <path id="{ident(p).replace('wall-','ledge-' if ledge else 'wall-')}" data-layer="{layer}" class="rm-s-wall_built"{extra} d="{d}"/>'
out=[]
def group(i,name,body): out.append(f'<g id="{i}" data-name="{name}">\n'+'\n'.join(body)+'\n</g>')
for i,name,cx,cy,t in [('north-wing','North wing',1024,576,0),('east-wing','East wing',1536,960,1),('south-east-wing','South-east wing',1280,1536,0),('south-west-wing','South-west wing',768,1536,0),('west-wing','West wing',512,960,1)]:
    f=rot(cx,cy,t); g=lambda P:Polygon([f(p) for p in P.exterior.coords],[[f(p) for p in r.coords] for r in P.interiors])
    assert wing_floor.geom_type=='Polygon', wing_floor.geom_type
    b=[floor(g(wing_floor),'L0')]
    for m in (0,1): b.append(floor(g(Polygon(mir(BAL,0,m))),'L1'))
    s=[f(p) for p in SHAFT]; b.append(wall(s+s[:1],extra=' data-pit="1"'))
    b+=[wall([f(p) for p in w],ledge=is_ledge(w)) for w in wing_walls]
    if HIDDEN: b+=[wall([f(p) for p in w],'walls-hidden') for w in merge(four([HID]))]
    group(i,name,b)
H=[(1020,864),(1005,864),(1005,870),(1001,874),(1001,892),(993,892),(993,900),(1001,900),(1001,956),(993,956),(993,964),(1001,964),(1001,982),(1005,986),(1005,992),(1020,992)]
R=[(1011,992),(1011,999),(1004,1006),(1004,1042),(1011,1049),(1011,1057)]
K=[(1017,800),(1017,864)]
S=[(x,y+512) for x,y in SHAFT]
# the pit's outline runs along the bridge from the south rim and round the platform under the machine
i=S.index((1028,1102)); S=S[i:]+S[:i]
if S[1]==(1020,1102): S=[S[0]]+S[:0:-1]
assert S[0]==(1028,1102) and S[-1]==(1020,1102),S
S+=[(1020,1095),(1017,1092),(1017,1084),(1020,1081),(1028,1081),(1031,1084),(1031,1092),(1028,1095)]
RS=[(x,y+512) for x,y in RING]
half=[H,R,K,[(1020,1057),(1005,1057),(993,1069),(993,1107),(1005,1119),(1024,1119)]]
mw=merge(half+[mir(l,1,0) for l in half])
sym=lambda l: Polygon(l+[(2048-x,y) for x,y in l[::-1]])
mf=unary_union([sym(H),sym(R),sym(K),Polygon(RS)]).difference(Polygon(S))
group('middle-building','Middle building',[floor(mf,'L0'),floor(Polygon([(1017,768),(1031,768),(1031,800),(1017,800)]),'L0').replace('floor-L0','context'),wall(S+S[:1],extra=' data-pit="1"')]+[wall(w) for w in mw])
src=open('drawing.svg').read()
if '<g ' in src: src=src[:src.index('<g ')]+'</svg>\n'  # the placed file is the last round's drawing
open('out/drawing.svg','w').write(src.replace('</svg>','\n'.join(out)+'\n</svg>'))
print(len(wing_walls),'walls a wing;',len(mw),'middle; own ids',n[0],'traced ids',len(used))

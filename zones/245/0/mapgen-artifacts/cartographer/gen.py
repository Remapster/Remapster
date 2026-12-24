# draws out/drawing.svg from street coordinates (t across, q along), see rot.py
import sys,re,math
sys.path.insert(0,'scratch')
from shapely.geometry import Polygon,box,Point
from shapely.ops import unary_union
C=3**.5/2
def P(t,q): return (round(1200+t*C-q*.5),round(700+t*.5+q*C))
def pts(l): 
    o=[]
    for a in l:
        p=P(*a)
        if not o or o[-1]!=p:o.append(p)
    return o
groups={}
names={}
n={'wall':0,'floor':0}
def G(g,name=None):
    groups.setdefault(g,[]);
    if name:names[g]=name
def add(g,s):groups.setdefault(g,[]).append(s)
def nid(k):n[k]+=1;return f'{k}-{n[k]}'
def wall(g,l,layer='walls',closed=False,extra=''):
    tag='polygon' if closed else 'polyline'
    add(g,f'<{tag} id="{nid("wall")}" class="rm-s-wall_built" data-layer="{layer}"{extra} points="{" ".join(f"{x},{y}" for x,y in pts(l))}"/>')
def fpath(geom):
    d=[]
    for pg in (geom.geoms if hasattr(geom,'geoms') else [geom]):
        for r in [pg.exterior,*pg.interiors]:
            d.append('M'+' L'.join(f'{x},{y}' for x,y in pts(list(r.coords)[:-1]))+' Z')
    return ' '.join(d)
def floor(g,geom,layer,cls='rm-f-floor_built',extra=''):
    add(g,f'<path id="{nid("floor")}" class="{cls}" data-layer="{layer}"{extra} fill-rule="evenodd" d="{fpath(geom)}"/>')
def room(g,sub,paths,cls='rm-s-room'):
    d=' '.join('M'+' L'.join(f'{x},{y}' for x,y in pts(l)) if isinstance(l,list) else l for l in paths)
    s=f' data-sub-area="{sub}"' if sub else ''
    add(g,f'<path id="{nid("floor")}" class="{cls}" data-layer="interiors"{s} d="{d}"/>')
B=lambda t0,q0,t1,q1:box(t0,q0,t1,q1)
D=4 # half a door
for g,nm in [('crossing','Exit crossing and residential ramp'),('square',"Holy Owen's Square"),('north-street','Street by the auction house'),('market-bridge','Market Bridge'),('south-street','Street by the south gate'),('walkway','East walkway'),('approaches','Ways out')]:G(g,nm)
for r in (454,455,456,457,458,459,460,461,462,463,465):G(f'room-{r}',f'Room {r}')
G('inn-passage','Passage from the inn to the hall');G('hall-passage',"Passage from the hall to Aldo's Room");G('shop-passage','Passage between the lower shops')

# ---- shapes shared by floors and walls
W1=[(-29,293),(-8,293),(-8,312),(-29,312)]
E1=[(17,293),(43,293),(43,312),(17,312)]
W2=[(-29,471),(-15,471),(-15,492),(-29,492)]
E2=[(24,471),(43,471),(43,492),(24,492)]
W3=[(t,q+358) for t,q in W1]
E3=[(t,q+358) for t,q in E1]
hole=[(-4,21),(12,21),(17,24),(17,30),(13,34),(-5,34),(-9,30),(-9,24)]
# stairs out: north and south sides, west then east
wn=[(-21,-33),(-50,-34),(-70,-36)];ws=[(-21,-14),(-50,-15),(-70,-17)]
wn2=[(-70,-36),(-90,-40),(-110,-44),(-130,-50),(-140,-53)];ws2=[(-70,-17),(-90,-21),(-110,-25),(-130,-30),(-140,-33)]
en=[(30,-33),(42,-33)];es=[(30,-15),(42,-15)]
en2=[(42,-33),(62,-34),(92,-38),(122,-45),(152,-54)];es2=[(42,-15),(62,-15),(92,-19),(122,-25),(152,-34)]
oct_=[(-20,2),(-34,15),(-34,37),(-20,51),(-7,51),(16,51),(30,51),(43,37),(43,15),(29,2)]

# ---- floor, level 0
cross=unary_union([B(-21,-49,30,2),B(-8,-100,17,-49),B(-15,-184,23,-100),Polygon(wn+ws[::-1]),Polygon(en+es[::-1])])
floor('crossing',cross,'floor-L0')
sq=unary_union([Polygon(oct_),B(-7,51,16,79),B(-31,79,61,107),B(-28,107,61,114),B(-66,114,61,148),B(-66,148,48,187),B(61,119,67,127)]).difference(Polygon(hole))
floor('square',sq,'floor-L0')
ns=unary_union([B(-95,187,-29,270),B(-29,187,37,193),B(-29,193,31,265),B(-29,265,37,293),B(-7,293,16,312),B(-29,293,24,312)]).difference(unary_union([Polygon(W1),Polygon(E1)]))
floor('north-street',ns,'floor-L0')
mb=unary_union([B(-29,312,34,372),B(-29,372,48,394),B(-29,394,36,651),B(36,394,48,410),B(36,552,48,593),
  B(34,350,43,358),B(36,426,43,434),B(36,529,43,537),B(34,606,43,614)]).difference(unary_union([Polygon(W2),Polygon(E2),B(34,593,36,606),B(34,614,36,651)]))
floor('market-bridge',mb,'floor-L0')
ss=unary_union([B(-29,651,36,671),B(-29,671,36,758),B(36,676,54,722),B(36,728,48,764),B(-29,758,48,801),B(48,764,61,801),B(-29,801,55,818),B(45,818,55,833),B(-15,818,26,827),B(-6,827,14,891),B(61,785,67,793)]).difference(unary_union([Polygon(W3),Polygon(E3)]))
floor('south-street',ss,'floor-L0')
# ---- ways out
floor('approaches',Polygon(wn2+ws2[::-1]),'context')
floor('approaches',Polygon(en2+es2[::-1]),'context')
floor('approaches',unary_union([B(-6,891,14,908),B(-31,908,60,985)]),'context')
# ---- level 1
wk=unary_union([B(48,148,61,193),B(37,183,48,193),B(31,193,61,265),B(37,265,61,312),B(34,312,61,372),B(48,372,61,410),B(36,410,61,492),B(36,492,61,552),B(48,552,61,593),B(34,593,61,671),B(36,671,61,728),B(48,728,61,764),B(61,426,67,434),B(61,529,67,537)]).difference(unary_union([Polygon(E1),Polygon(E2),Polygon(E3)]))
floor('walkway',wk,'floor-L1')
floor('market-bridge',B(-9,378,17,394),'floor-L1')
floor('market-bridge',B(-9,570,17,585),'floor-L1')

# ---- walls: crossing
wall('crossing',ws[::-1]+[(-20,2),(-34,15),(-34,37),(-20,51),(-7,51),(-7,79),(-31,79),(-31,107),(-28,107),(-28,114),(-66,114),(-66,187),(-29,187)])
wall('crossing',es[::-1]+[(29,2),(43,15),(43,37),(30,51),(16,51),(16,79),(61,79),(61,119),(67,119)])
wall('crossing',wn[::-1]+[(-21,-49),(-8,-49),(-8,-100),(-15,-100),(-15,-184)])
wall('crossing',en[::-1]+[(30,-49),(17,-49),(17,-100),(23,-100),(23,-184)])
wall('crossing',[(-20,2),(-9,2)]);wall('crossing',[(29,2),(17,2)])
wall('square',hole,closed=True)
wall('square',[(-15,79),(-15,103),(-19,107),(-31,107)])
wall('square',[(25,79),(25,104),(28,107),(36,107),(39,104),(39,79)])
# ---- west edge, one line, and the towers on it
wall('north-street',[(-29,187),(-29,818)])
wall('north-street',W1);wall('market-bridge',W2);wall('south-street',W3)
wall('north-street',E1,closed=True);wall('market-bridge',E2,closed=True);wall('south-street',E3,closed=True)
# ---- east wall, open at the doors
wall('walkway',[(67,127),(61,127),(61,426),(67,426)])
wall('walkway',[(67,434),(61,434),(61,529),(67,529)])
wall('walkway',[(67,537),(61,537),(61,785),(67,785)])
# ---- walkway's west edge and its stairs
wall('walkway',[(61,148),(48,148),(48,183)])
wall('walkway',[(37,154),(37,193),(31,193),(31,265),(37,265),(37,293)])
wall('walkway',[(34,312),(34,372),(48,372),(48,410)])
wall('walkway',[(36,384),(36,471)])
wall('walkway',[(36,492),(36,580)])
wall('walkway',[(48,552),(48,593),(34,593),(34,651)])
wall('walkway',[(36,671),(36,758)])
wall('walkway',[(48,728),(48,764),(61,764)])
# ---- sunken middle: ledges, stairs down, bridges
for y in(394,570):
    for a,b in((-29,-9),(-9,17),(17,36)): wall('market-bridge',[(a,y),(b,y)])
wall('market-bridge',[(-9,378),(17,378)]);wall('market-bridge',[(-9,585),(17,585)])
for t in(-9,17): wall('market-bridge',[(t,342),(t,378)]);wall('market-bridge',[(t,585),(t,622)])
for a,b in((378,394),(570,585)):
    for t in(-9,17): wall('market-bridge',[(t,a),(t,b)],'walls-hidden')
# under the walkway
for t0,q in((34,354),(36,430),(36,533),(34,610)):
    for s in(-D,D): wall('walkway',[(t0,q+s),(43,q+s)],'walls-hidden')
wall('walkway',[(36,676),(54,676),(54,722),(36,722)],'walls-hidden')
# ---- south gate
wall('south-street',[(67,793),(61,793),(61,801),(55,801),(55,833),(45,833)])
wall('south-street',[(45,818),(26,818),(26,827),(14,827),(14,908),(60,908)])
wall('south-street',[(45,818),(45,908)])
wall('south-street',[(-29,818),(-15,818),(-15,827),(-6,827),(-6,908),(-38,908),(-38,818),(-29,818)])

# ---- rooms (gap at each door)
room('room-454',454,[[(67,789-D),(67,782),(92,782),(92,797),(141,797),(141,812),(131,812),(131,893),(114,893),(114,867),(67,867),(67,789+D)]])
room('room-455',455,[[(67,123-D),(67,117),(76,117),(76,80),(128,80),(128,117),(156,117),(156,123-D)],[(156,123+D),(156,130),(128,130),(128,139),(76,139),(76,130),(67,130),(67,123+D)]])
room('room-455',455,[[(76,117),(89-D,117)],[(89+D,117),(115-D,117)],[(115+D,117),(128,117)],[(102,117),(102,80)]])
room('inn-passage',None,[[(156,117),(184,117),(184,184)],[(171,184),(171,130),(156,130)]])
room('room-456',456,[[(178-D,184),(154,184),(154,230),(184,230),(184,237),(223-D,237)],[(223+D,237),(229,237),(229,184),(178+D,184)]])
room('hall-passage',None,[[(184,237),(152,237),(152,251)],[(190,251),(229,251),(229,237)]])
room('room-457',457,[[(158-D,251),(152,251),(152,278),(190,278),(190,251),(158+D,251)]])
for r,q0,q1,dq in((458,411,450,430),(459,513,553,533)):
    room(f'room-{r}',r,[[(67,dq-D),(67,q0),(133,q0),(133,q1),(67,q1),(67,dq+D)]])
room('room-461',461,[[(61,411),(109,411),(109,450),(61,450)]],'rm-s-room_below')
room('room-460',460,[[(61,513),(109,513),(109,520-D)],[(109,520+D),(109,553),(61,553)]],'rm-s-room_below')
room('shop-passage',None,[[(109,513),(124,513),(124,553)],[(124,591),(109,591),(109,553)]],'rm-s-room_below')
room('room-463',463,[[(124,584-D),(124,553),(190,553),(190,591),(124,591),(124,584+D)]])
def arc():
    o=[(61,319)]
    return o+[(78+20*math.sin(math.radians(a)),338.5-19.5*math.cos(math.radians(a))) for a in range(0,181,20)]+[(61,358)]
room('room-462',462,[arc()])
room('room-465',465,[[(61,603),(101,603),(101,639),(61,639)]])

# the parts of the lower rooms under the walkway (F030)
U=61
for r,l in ((462,[[(43,350),(43,331),(51,331),(51,319),(U,319)],[(43,358),(U,358)]]),
  (461,[[(43,430-D),(43,411),(U,411)],[(43,430+D),(43,450),(U,450)]]),
  (460,[[(43,533-D),(43,513),(U,513)],[(43,533+D),(43,553),(U,553)]]),
  (465,[[(43,610-D),(43,603),(U,603)],[(43,610+D),(43,639),(U,639)]])):
    for x in l: wall(f'room-{r}',x,'walls-hidden')

src=open('drawing.svg').read();head=src[:src.index('</defs>')+7]
out=head+'\n'
for g,l in groups.items():
    out+=f'<g id="{g}" data-name="{names[g]}">\n'+'\n'.join(l)+'\n</g>\n'
open('out/drawing.svg','w').write(out+'</svg>\n')

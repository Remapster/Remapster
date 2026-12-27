"""Draws out/drawing.svg for 72/5 from the module sizes measured in walls.svg."""
import re, sys
from shapely.geometry import box, Polygon, LineString
from shapely.ops import unary_union, linemerge
M = lambda y: 2176 - y                      # the map mirrors about y 1088
C = [(960,896),(1152,896),(832,960),(1088,960),(1216,960),(704,1024),(896,1024),(1024,1024)]
C += [(x, M(y)) for x, y in C] + [(832,1088)]
L = {(832,896):'ES',(1024,896):'WS',(1216,896):'WS',(768,960):'ES',(896,960):'WS',
     (1024,960):'NE',(1280,960):'WS',(768,1024):'WN',(832,1024):'ES',(1088,1024):'WN'}
L.update({(x, M(y)): d.translate(str.maketrans('NS','SN')) for (x, y), d in list(L.items())})
S = {(896,896):'WE',(1152,960):'WE',(960,1024):'WE',(704,1088):'NS',(1024,1088):'NS'}
S.update({(x, M(y)): d for (x, y), d in list(S.items())})
D = dict(N=(0,-1), S=(0,1), W=(-1,0), E=(1,0))
gates, parts = set(), [box(x-29,y-29,x+29,y+29) for x, y in C]
def arm(x, y, d):
    dx, dy = D[d]
    r = 35 if (x+64*dx, y+64*dy) in C else 32    # to the chamber's wall, else halfway
    gx, gy = x+r*dx, y+r*dy
    gates.add((gx, gy, 'v' if dx else 'h'))
    return box(min(x,gx)-12*abs(dy), min(y,gy)-12*abs(dx), max(x,gx)+12*abs(dy), max(y,gy)+12*abs(dx))
for P in (L, S):
    for (x, y), ds in P.items():
        parts += [arm(x, y, d) for d in ds] + [box(x-12, y-12, x+12, y+12)]
net = unary_union(parts)
nh = [box(948,829,972,867), box(899,772,1021,829),
      Polygon([(907,772),(907,747),(897,737),(1023,737),(1013,747),(1013,772)])]
north = unary_union(nh)
south = Polygon([(x, M(y)) for x, y in north.exterior.coords])
east = unary_union([box(1268,992,1292,1184), box(1219,1027,1340,1149), box(1122,1076,1219,1100),
      Polygon([(1340,1035),(1365,1035),(1375,1025),(1375,1151),(1365,1141),(1340,1141)])])
gates |= {(960,867,'h'),(960,M(867),'h'),(1280,992,'h'),(1280,1184,'h'),(1185,1088,'v')}
allf = unary_union([net, north, south, east])
# F004: the columns in the low courts; north and south ones 2 px outward, clear of the ledge's line
def ns(x, y): return [(x,y-4),(x+3,y-2),(x+3,y+1),(x,y+3),(x-3,y+1),(x-3,y-2)]
COL = {'wall-t312d9': ('east-hall', [(1349,1057),(1352,1057),(1354,1060),(1352,1063),(1349,1063),(1347,1060)]),
       'wall-t22728': ('north-hall', ns(934,762)), 'wall-t6ad8c': ('north-hall', ns(986,762))}
for new, old, a in (('wall-tfa584','wall-t312d9','east-hall'), ('wall-t59977','wall-t22728','south-hall'), ('wall-t71df8','wall-t6ad8c','south-hall')):
    COL[new] = (a, [(x, M(y)) for x, y in COL[old][1]])
ARC = {frozenset([(897,737),(1023,737)]), frozenset([(897,1439),(1023,1439)]), frozenset([(1375,1025),(1375,1151)])}
def clean(cs):
    cs = [(round(x), round(y)) for x, y in cs]; closed = cs[0] == cs[-1]
    if closed: cs = cs[:-1]
    def flat(a, b, c): return (b[0]-a[0])*(c[1]-b[1]) == (b[1]-a[1])*(c[0]-b[0])
    n = len(cs)
    return [p for i, p in enumerate(cs) if (not closed and i in (0, n-1)) or not flat(cs[i-1], p, cs[(i+1) % n])], closed
def path(cs):
    cs, closed = clean(cs); out = 'M%d,%d' % cs[0]
    for a, b in zip(cs, cs[1:] + (cs[:1] if closed else [])):
        if frozenset([a, b]) in ARC:
            ox, oy = ((1, 0) if a[0] == b[0] else (0, -1 if a[1] < 1088 else 1))
            # radius 85 as two curves (compose takes 8 points of each): px along the chord, px out
            q = lambda t, h: '%d,%d' % (round(a[0]+(b[0]-a[0])*t/126)+h*ox, round(a[1]+(b[1]-a[1])*t/126)+h*oy)
            out += ' C%s %s %s C%s %s %s' % (q(17,19), q(40,28), q(63,28), q(86,28), q(109,19), q(126,0))
        elif closed and b == cs[0] and a == cs[-1]: pass
        else: out += ' L%d,%d' % b
    return out + (' Z' if closed else '')
def lines(g):
    g = linemerge(g) if g.geom_type != 'LineString' else g
    return [g] if g.geom_type == 'LineString' else [x for x in g.geoms if x.length > 0]
halls = {'north-hall': north, 'east-hall': east, 'south-hall': south}
areas = {'ruins': 'Chambers and corridors', 'north-hall': 'North hall', 'east-hall': 'East hall', 'south-hall': 'South hall'}
body = {a: [] for a in areas}; n = 0
def wall(a, d, i='wall'):
    global n; n += 1
    body[a].append(f'<path id="{i}-{n}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>')
body['ruins'].append('<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="%s"/>'
    % ' '.join(path(r.coords) for r in [allf.exterior, *allf.interiors, *(Polygon(p).exterior for _, p in COL.values())]))
hb = unary_union(list(halls.values()))
for ln in lines(allf.boundary.difference(hb.buffer(0.01, join_style=2))): wall('ruins', path(ln.coords))
for a, h in halls.items():
    for ln in lines(allf.boundary.intersection(h.buffer(0.01, join_style=2))):
        if ln.length > 1: wall(a, path(ln.coords))
OPEN = 5   # half opening on the centre line; square caps leave 7 px clear, the neck is 6.5
for x, y, o in sorted(gates):
    a = next((k for k, h in halls.items() if h.buffer(1).contains(LineString([(x, y-.5), (x, y+.5)])) ), 'ruins')
    for s in (-1, 1):
        wall(a, f'M{x},{y+12*s} L{x},{y+OPEN*s}' if o == 'v' else f'M{x+12*s},{y} L{x+OPEN*s},{y}')
wall('north-hall', 'M907,772 L941,772 L941,761 A19,19 0 0 1 979,761 L979,772 L1013,772', 'ledge')
wall('south-hall', 'M907,1404 L941,1404 L941,1415 A19,19 0 0 0 979,1415 L979,1404 L1013,1404', 'ledge')
wall('east-hall', 'M1340,1035 L1340,1069 L1351,1069 A19,19 0 0 1 1351,1107 L1340,1107 L1340,1141', 'ledge')
for i, (a, p) in COL.items():
    body[a].append(f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{path(Polygon(p).exterior.coords)}"/>')
src = open('drawing.svg').read()
g = '\n'.join(f'<g id="{a}" data-name="{areas[a]}">\n' + '\n'.join(body[a]) + '\n</g>' for a in areas)
open('out/drawing.svg', 'w').write(src[:src.index('</defs>')+7].rstrip() + '\n' + g + '\n</svg>\n')
print(n, 'lines', allf.geom_type, len(allf.interiors), 'inner rings', len(gates), 'gates')

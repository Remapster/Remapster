"""Draws out/drawing.svg of 56/4 from the walkable floor and lines set by hand.
r0 only: from r1 on out/drawing.svg is edited in place. Do not run this again."""
import json, re
from shapely.geometry import shape, Polygon, Point, LineString, box
from shapely.ops import unary_union

g = shape(json.load(open('walkable.geojson'))['features'][0]['geometry'])

# passages: (box of the way beyond, the two points of the opening on the map's edge)
PASS = {
    'west-door': (box(800, 1114, 832, 1126), 'x', 832, (1114, 1126), -1),
    'northwest-door': (box(858, 992, 871, 1024), 'y', 1024, (858, 871), -1),
    'north-door': (box(1056, 794, 1088, 806), 'x', 1088, (794, 806), -1),
    'south-door': (box(1050, 1344, 1063, 1376), 'y', 1344, (1050, 1063), 1),
}

def big(p):
    return p if p.geom_type == 'Polygon' else max(p.geoms, key=lambda q: q.area)

def smooth(p, r, tol=1.1):
    """close nooks and take off thorns narrower than 2 r, then drop needless points"""
    k = dict(join_style=2, mitre_limit=2)
    p = big(p.buffer(r, **k).buffer(-r, **k))
    p = big(p.buffer(-r, **k).buffer(r, **k))
    return Polygon(p.exterior).simplify(tol)

def clean(p):
    out = smooth(Polygon(p.exterior), 2.6)
    holes = []
    for h in p.interiors:
        h = Polygon(h)
        if h.area / 2.56 >= 9:
            holes.append(smooth(h, 2.6 if h.area > 900 else 1).exterior)
    rnd = lambda r: [(round(x), round(y)) for x, y in r.coords][:-1]
    return Polygon(out.exterior, holes), rnd

def dedupe(pts):
    out = []
    for q in pts:
        if not out or out[-1] != q:
            out.append(q)
    if out[0] == out[-1]:
        out.pop()
    return out

# flush the ways out, so that smoothing leaves them square
base = unary_union([g, box(858, 1023, 871, 1036), box(1050, 1330, 1063, 1345)] +
                   [b.buffer(0.01) for b, *_ in PASS.values()])
base = Polygon(base.exterior, base.interiors) if base.geom_type == 'Polygon' else max(base.geoms, key=lambda q: q.area)
# two thorns of the cavern's rim, and the posts of the gate in the south tunnel
base = big(base.difference(unary_union([box(1008, 960, 1020, 974.5), box(1157, 1073.5, 1168, 1086),
                                        box(1040, 1086, 1049.6, 1100), box(1063.4, 1086, 1072, 1100)])))
sm, rnd = clean(base)
ring = dedupe(rnd(sm.exterior))

def beyond(q, axis, at, sign):
    v = q[0] if axis == 'x' else q[1]
    return (v - at) * sign >= -1.5

mark = []
for name, (b, axis, at, (lo, hi), sign) in PASS.items():
    near = b.buffer(4)
    idx = [i for i, q in enumerate(ring) if near.contains(Point(q)) and beyond(q, axis, at, sign)]
    n = len(ring)
    start = next(i for i in idx if (i - 1) % n not in idx)
    k = 0
    while (start + k) % n in idx:
        k += 1
    prev = ring[(start - 1) % n]
    w = prev[1] if axis == 'x' else prev[0]
    ends = (lo, hi) if abs(w - lo) < abs(w - hi) else (hi, lo)
    pts = [(at, e) if axis == 'x' else (e, at) for e in ends]
    ring = (ring[start:] + ring[:start])[k:]
    ring = dedupe(ring + pts)
    mark.append(tuple(pts))

cav = box(1000, 1000, 1176, 1050)
rocks = [dedupe(rnd(r)) for r in sm.interiors if not cav.contains(Polygon(r).centroid)]

def insert(_, pt):
    """pt becomes a corner of the nearest wall, on the nearest stretch of it."""
    seg = lambda c, i: LineString([c[i], c[(i + 1) % len(c)]])
    c, i = min(((c, i) for c in [ring] + rocks for i in range(len(c))), key=lambda t: seg(*t).distance(Point(pt)))
    for q in (c[i], c[(i + 1) % len(c)]):
        if Point(q).distance(Point(pt)) < 3:
            return q
    q = seg(c, i).interpolate(seg(c, i).project(Point(pt)))
    q = (round(q.x), round(q.y))
    c.insert(i + 1, q)
    return q

# the two rock spurs: one shape, turned by 180 degrees about (1088, 1024)
turn = lambda l: [(2176 - x, 2048 - y) for x, y in l]
W = [(1027, 1075), (1027, 1061), (1031, 1054), (1044, 1052), (1047, 1044), (1050, 1036), (1047, 1028), (1047, 1021), (1051, 1016), (1060, 1015), (1066, 1018), (1067, 1021)]
E = [(1067, 1027), (1063, 1032), (1063, 1037), (1067, 1043), (1074, 1047), (1078, 1058), (1083, 1068), (1083, 1075)]
spurs = {}
for nm, f in (('south', lambda l: l), ('north', turn)):
    for side, l in (('a', W), ('b', E)):
        l = f(l)
        outer = 0 if side == 'a' else -1
        l[outer] = insert(None, l[outer])
        spurs[nm + side] = l

# the terrace over the ramp in the four chambers, same shape
T = [(859, 1094), (860, 1100), (858, 1107), (858, 1116), (864, 1120)]
terr = {'west': T, 'middle': [(x + 128, y) for x, y in T]}
R = [(904, 1061), (912, 1062), (922, 1063), (926, 1062), (929, 1056)]
terr['northwest'] = R
terr['east'] = [(x + 320, y - 75) for x, y in R]
for k in terr:
    terr[k][0] = insert(None, terr[k][0])

# hollows with water
HW = [(1047, 1021), (1040, 1020), (1035, 1017), (1030, 1010), (1028, 1003), (1021, 1002), (1018, 1009), (1014, 1014), (1007, 1015), (1002, 1020), (1003, 1029), (1013, 1032), (1015, 1040), (1020, 1046), (1026, 1045), (1036, 1040), (1041, 1030), (1047, 1028)]
HN = [(1068, 1021), (1074, 1015), (1080, 1008), (1086, 1003), (1090, 1003), (1091, 1008), (1088, 1013), (1087, 1018), (1082, 1021)]
HS = [(1108, 1027), (1102, 1033), (1100, 1038), (1096, 1034), (1093, 1027)]
hollows = {'west': HW, 'east': turn(HW), 'north': HN, 'south': HS}
pillar = [(1077, 1036), (1083, 1032), (1091, 1033), (1096, 1040), (1092, 1048), (1086, 1049), (1078, 1042)]

d = lambda pts, close=False: 'M' + ' L'.join(f'{x},{y}' for x, y in pts) + (' Z' if close else '')
groups = {}
def add(area, name, layer, cls, path, **kw):
    ids = sum((v for v in groups.values()), [])
    kind = {'floor': 'floor', 'ledge': 'ledge'}.get(name, 'wall')
    n = 1 + sum(f'id="{kind}-' in s for s in ids)
    extra = ''.join(f' data-{k}="{v}"' for k, v in kw.items())
    rule = ' fill-rule="evenodd"' if layer.startswith('floor') and path.count('M') > 1 else ''
    groups.setdefault(area, []).append(f'<path id="{kind}-{n}" class="{cls}" data-layer="{layer}"{rule}{extra} d="{path}"/>')

NAMES = {'caves': 'Tunnels and chambers', 'cavern': 'Cavern', 'terraces': 'Terraces', 'passages': 'Passages'}
holes = rocks + list(hollows.values()) + [pillar]
add('caves', 'floor', 'floor-L0', 'rm-f-floor_field', ' '.join([d(ring, 1)] + [d(h, 1) for h in holes]))
starts = {m[1]: m[0] for m in mark}
n = len(ring)
for m in mark:
    i = ring.index(m[1]); run = [ring[i]]
    while True:
        i = (i + 1) % n; run.append(ring[i])
        if ring[i] in starts.values():
            break
    add('caves', 'wall', 'walls', 'rm-s-wall', d(run))
for r in rocks:
    add('caves', 'wall', 'walls', 'rm-s-wall', d(r, 1))
for l in spurs.values():
    add('cavern', 'ledge', 'walls', 'rm-s-wall', d(l))
for h in hollows.values():
    add('cavern', 'ledge', 'walls', 'rm-s-wall', d(h))
add('cavern', 'wall', 'walls', 'rm-s-wall', d(pillar, 1))
add('cavern', 'floor', 'floor-L1', 'rm-f-floor_built', d([(1067, 1021), (1109, 1021), (1109, 1027), (1067, 1027)], 1))
for y in (1021, 1027):
    add('cavern', 'wall', 'walls', 'rm-s-wall_built', d([(1067, y), (1109, y)]))
for l in terr.values():
    add('terraces', 'ledge', 'walls', 'rm-s-wall', d(l))
for name, (b, *_r) in PASS.items():
    x0, y0, x1, y1 = map(round, b.bounds)
    add('passages', 'floor', 'context', 'rm-f-floor_field', d([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 1))
# storehouses: deck and stair, both sides of the aisle; the same in three chambers
for area, label, dx, dy in (('storehouses-west', 'Storehouses, west', 0, 0), ('storehouses-middle', 'Storehouses, middle', 64, 64), ('storehouses-east', 'Storehouses, east', 128, 64)):
    NAMES[area] = label
    poly = Polygon(ring)
    for wall, inner, foot in ((839, 855, 857), (889, 874, 872)):
        mv = lambda l: [(x + dx, y + dy) for x, y in l]
        s = 1 if inner > wall else -1
        add(area, 'floor', 'floor-L1', 'rm-f-floor_built', d(mv([(wall, 1304), (foot, 1304), (foot, 1312), (inner, 1312), (inner, 1331), (wall, 1331)]), 1))
        add(area, 'ledge', 'walls', 'rm-s-wall_built', d(mv([(wall, 1304), (foot - 3 * s, 1304)])))
        add(area, 'ledge', 'walls', 'rm-s-wall_built', d(mv([(wall + 7 * s, 1312), (inner, 1312), (inner, 1331), (wall, 1331)])))

src = open('drawing.svg').read()
body = '\n'.join(f'<g id="{a}" data-name="{NAMES[a]}">\n' + '\n'.join(s) + '\n</g>' for a, s in groups.items())
open('out/drawing.svg', 'w').write(src.replace('</svg>', body + '\n</svg>'))
print(len(ring), 'corners;', len(rocks), 'rocks;', Polygon(ring).is_valid, mark)

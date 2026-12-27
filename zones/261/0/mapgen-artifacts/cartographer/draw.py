"""Writes out/drawing.svg: the ways from ways.py, cut at the exits and cave mouths, and the coast."""
import re
import sys
import shapely
from shapely import set_precision
from shapely.geometry import LineString, Polygon, box
import ways

LEVEL, TOL = 1.8, 1.1
OUT = 'out/drawing.svg'

# exits: (group, name, the part past the zone line, how far to draw it)
EXITS = [
    ('yahse-west', 'Way to Yahse Hunting Grounds, west', box(770, 600, 845, 700), box(770, 664, 845, 700)),
    ('yahse-middle', 'Way to Yahse Hunting Grounds, middle', box(1020, 592, 1100, 668), box(1020, 632, 1100, 668)),
    ('yahse-east', 'Way to Yahse Hunting Grounds, east', box(1285, 650, 1355, 733), box(1285, 698, 1355, 733)),
    ('adoulin-road', 'Road to Western Adoulin', box(1429, 860, 1545, 897), box(1429, 860, 1508, 897)),
]
MOUTHS = [box(560, 1230, 654, 1312), box(956, 1412, 1010, 1490)]

# caves by hand from the walkable floor: two sides from the mouth to the zone line, then the way beyond
CAVES = [
    ('sih-gates-west', 'Cave to Sih Gates, west',
     [(654, 1290), (645, 1292), (636, 1291), (631, 1286), (632, 1276)],
     [(654, 1300), (644, 1300), (636, 1298), (629, 1293), (624, 1285), (624, 1276)],
     [(632, 1276), (631, 1272), (625, 1264), (614, 1260), (604, 1261), (598, 1254), (600, 1248), (592, 1248), (592, 1254),
      (598, 1263), (610, 1268), (621, 1268), (624, 1276)]),
    ('sih-gates-south', 'Cave to Sih Gates, south',
     [(956, 1421), (966, 1420), (975, 1422), (981, 1428), (985, 1436), (984, 1446)],
     [(956, 1430), (966, 1428), (973, 1429), (978, 1434), (976, 1440), (976, 1446)],
     [(984, 1446), (980, 1454), (969, 1460), (958, 1459), (952, 1465), (952, 1472), (944, 1472), (947, 1462), (956, 1453),
      (966, 1452), (972, 1450), (976, 1446)]),
]


def whole(g):
    return set_precision(g, 1.0)


def d_ring(c):
    p = list(c)[:-1]
    return 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in p) + ' Z'


def d_poly(p):
    return ' '.join(d_ring(r.coords) for r in [p.exterior, *p.interiors])


def d_line(c, close=False):
    return 'M' + ' L'.join(f'{x:.0f},{y:.0f}' for x, y in c)


def lines(g):
    g = shapely.line_merge(g) if g.geom_type == 'MultiLineString' else g
    return [q for q in getattr(g, 'geoms', [g]) if q.geom_type == 'LineString' and q.length > 3]


low, sea = ways.shapes(LEVEL)
raw = low.difference(sea)
bays = box(1322, 936, 1440, 1320)
w = ways.smooth(raw, 2.0)
w = w.difference(bays).union(ways.smooth(w.intersection(bays.buffer(8)), 4.5).intersection(bays))
w = shapely.union_all(ways.rings(w, TOL))
if w.geom_type != 'Polygon':
    print('pieces', [(round(p.area), [round(b) for b in p.bounds]) for p in w.geoms])
    w = max(w.geoms, key=lambda p: p.area)
w = whole(w)

main, cuts, ctx = w, [], []
for gid, name, past, shown in EXITS:
    piece = w.intersection(shown)
    piece = max(getattr(piece, 'geoms', [piece]), key=lambda p: p.area)
    ctx.append((gid, name, whole(piece)))
    main = main.difference(past)
    cuts.append(past)
for m in MOUTHS:
    main = main.difference(m)
    cuts.append(m)
main = whole(main)
if main.geom_type != 'Polygon':
    print('main pieces', [(round(p.area), [round(b) for b in p.bounds]) for p in main.geoms])
    main = max(main.geoms, key=lambda p: p.area)

# the three bays by hand: wall, shore at about -4 yalm, wall; the coast starts at the same corners
BAYS = [
    (box(1336, 943, 1375, 1007), [(1338, 947), (1353, 949), (1351, 960), (1350, 980), (1352, 1002), (1336, 1004)]),
    (box(1305, 1072, 1345, 1140), [(1307, 1076), (1322, 1077), (1319, 1088), (1318, 1110), (1321, 1131), (1305, 1132)]),
    (box(1305, 1198, 1345, 1270), [(1305, 1204), (1322, 1205), (1318, 1215), (1318, 1240), (1321, 1259), (1305, 1260)]),
]
COAST = [
    [(1539, 897), (1530, 897), (1527, 909), (1518, 910), (1512, 916), (1445, 917), (1438, 921), (1433, 929), (1431, 941),
     (1422, 942), (1416, 948), (1363, 948), (1353, 949)],
    [(1352, 1002), (1362, 1004), (1421, 1004), (1426, 1014), (1432, 1021), (1432, 1067), (1422, 1070), (1416, 1076),
     (1331, 1076), (1322, 1077)],
    [(1321, 1131), (1331, 1133), (1392, 1132), (1394, 1142), (1400, 1148), (1399, 1197), (1390, 1198), (1384, 1204),
     (1331, 1204), (1322, 1205)],
    [(1321, 1259), (1331, 1261), (1360, 1260), (1362, 1270), (1368, 1277), (1370, 1289), (1376, 1292), (1392, 1292),
     (1394, 1302), (1400, 1308), (1402, 1313)],
]


def replace_run(pts, b, new):
    inside = [b.covers(shapely.Point(p)) for p in pts]
    i = next(k for k in range(len(pts)) if inside[k] and not inside[k - 1])
    pts, inside = pts[i:] + pts[:i], inside[i:] + inside[:i]
    j = inside.index(False)
    print('bay', b.bounds, 'old', pts[-1], pts[:j], pts[j], 'left inside', sum(inside[j:]))
    if shapely.Point(pts[-1]).distance(shapely.Point(new[0])) > shapely.Point(pts[j]).distance(shapely.Point(new[0])):
        new = new[::-1]
    return new + pts[j:]


ext = list(main.exterior.coords)[:-1]
for b, new in BAYS:
    ext = replace_run(ext, b, new)
main = Polygon(ext, [h.coords for h in main.interiors])
assert main.is_valid

open_at = shapely.union_all([c.exterior for c in cuts]).buffer(0.8, cap_style='flat')
walls = [d_line(l.coords) for l in lines(main.exterior.difference(open_at))]
walls += [d_ring(h.coords) for h in main.interiors]

coast = [LineString(c) for c in COAST]

svg = open('drawing.svg').read()
head = svg[:svg.index('</defs>') + len('</defs>')]
o = [head]
n = {'floor': 0, 'wall': 0}


def el(kind, layer, cls, d, extra=''):
    n[kind] += 1
    o.append(f'<path id="{kind}-{n[kind]}" class="{cls}" data-layer="{layer}"{extra} d="{d}"/>')


o.append('<g id="jungle-ways" data-name="Ways of the Ceizak Battlegrounds">')
el('floor', 'floor-L0', 'rm-f-floor_field', d_poly(main), ' fill-rule="evenodd"')
for d in walls:
    el('wall', 'walls', 'rm-s-wall', d)
o.append('</g>')
o.append('<g id="coast" data-name="Coast of the Senroh Sea">')
for l in coast:
    el('wall', 'walls', 'rm-s-wall', d_line(l.coords))
o.append('</g>')
for gid, name, p in ctx:
    o.append(f'<g id="{gid}" data-name="{name}">')
    el('floor', 'context', 'rm-f-floor_field', d_poly(p), ' data-covered="no"')
    o.append('</g>')
for gid, name, a, b, past in CAVES:
    o.append(f'<g id="{gid}" data-name="{name}">')
    el('floor', 'floor-L0', 'rm-f-paper', d_line(a + b[::-1]) + ' Z')
    el('wall', 'walls', 'rm-s-trail', d_line(a))
    el('wall', 'walls', 'rm-s-trail', d_line(b))
    el('floor', 'context', 'rm-f-paper', d_line(past) + ' Z', ' data-covered="yes"')
    o.append('</g>')
o.append('</svg>\n')
open(OUT, 'w').write('\n'.join(o))
print('walls', len(walls), 'points', sum(d.count(',') for d in walls), 'coast', [(round(l.length), l.coords[0], l.coords[-1]) for l in coast])
for m in MOUTHS:
    print('mouth', main.boundary.intersection(m.exterior).bounds)

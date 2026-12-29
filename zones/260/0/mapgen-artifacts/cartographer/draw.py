"""Draws the floorplan: the sunken paths as the rock step beside them bounds them (contour at 0.8 yalm),
the shore and coast as polylines by hand after the -4 yalm contour and, past the data, after the game map."""
import re
import numpy as np
from scipy import ndimage as nd
from shapely.geometry import Polygon, LineString, MultiLineString, Point, box
from shapely.ops import unary_union, linemerge
import contourpy

S = 4
h = np.load('scratch/h.npy')
low = (h < 0.8)
low[:, 1470*S:] = False
lab, n = nd.label(low)
low = lab == lab[950*S, 1158*S]                       # the one connected piece
low = nd.gaussian_filter(low.astype(np.float32), 1.2)  # takes the pixel stairs off
rings = [Polygon(c / S) for c in contourpy.contour_generator(z=low).lines(0.5) if len(c) > 8]
rings = [r.buffer(0) for r in rings]
rings.sort(key=lambda r: -r.area)
F = rings[0]
for r in rings[1:]:
    if F.contains(r.representative_point()):
        F = F.difference(r)
F = F.buffer(0.9).buffer(-1.8).buffer(1.6)   # 0.7 px out: the top of the step
if F.geom_type != 'Polygon':
    print('pieces', [round(g.area) for g in F.geoms]); F = max(F.geoms, key=lambda g: g.area)

def simp(ring, tol):
    pts = list(ring.simplify(tol).coords)
    out = []
    for x, y in pts:
        p = (round(x), round(y))
        if not out or out[-1] != p: out.append(p)
    return out

def poly(tol=1.0):
    holes, dropped = [], []
    for r in F.interiors:
        a = Polygon(r).area
        (holes if a >= 100 else dropped).append(r)
    print('holes left out (px2):', sorted((round(Polygon(r).area, 1), tuple(round(v) for v in r.centroid.coords[0])) for r in dropped))
    print('small holes kept:', [(round(Polygon(r).area), tuple(round(v) for v in r.centroid.coords[0])) for r in holes if Polygon(r).area < 400])
    p = Polygon(simp(F.exterior, tol), [simp(r, tol) for r in holes])
    print('valid', p.is_valid, 'points', len(p.exterior.coords) + sum(len(r.coords) for r in p.interiors))
    return p.buffer(0)
P = poly()

SHORE = {   # north to south; ends are cut on the floor's edge
    'shore-north': [(1442, 844), (1439, 858), (1439, 867), (1443, 873), (1440, 883), (1441, 890), (1439, 896), (1442, 914)],
    'shore-middle': [(1411, 973), (1408, 986), (1407, 994), (1411, 1000), (1408, 1008), (1409, 1018), (1407, 1027), (1411, 1044)],
    'shore-south': [(1411, 1101), (1408, 1113), (1407, 1122), (1411, 1128), (1408, 1137), (1409, 1147), (1407, 1154),
                    (1411, 1160), (1408, 1169), (1409, 1178), (1407, 1187), (1411, 1204)],
}
EXIT = {    # boxes past which the floor belongs to the way out
    'exit-moh-gates-north': (box(985, 600, 1045, 686), 'yes'),
    'exit-moh-gates-west': (box(600, 1040, 709, 1112), 'yes'),
    'exit-ceizak-west': (box(755, 1349, 832, 1420), 'no'),
    'exit-ceizak-middle': (box(1010, 1316, 1090, 1420), 'no'),
    'exit-ceizak-east': (box(1265, 1349, 1340, 1420), 'no'),
}
rnd = lambda c: tuple(int(round(v)) for v in c)
def rp(p): return Polygon([rnd(c) for c in p.exterior.coords], [[rnd(c) for c in r.coords] for r in p.interiors])
def biggest(g): return max(getattr(g, 'geoms', [g]), key=lambda q: q.area)

L0 = P
for pts in SHORE.values():
    L0 = biggest(L0.difference(Polygon(pts + [(1530, pts[-1][1]), (1530, pts[0][1])])))
ctx = {}
for k, (b, cov) in EXIT.items():
    ctx[k] = rp(biggest(L0.intersection(b)))
    L0 = biggest(L0.difference(b))
L0 = rp(L0)
print('L0 valid', L0.is_valid, 'area', round(L0.area), {k: (v.is_valid, round(v.area)) for k, v in ctx.items()})

# the outer ring, cut at the exits and at the shores
edge = list(L0.exterior.coords)[:-1]
def kind(a, b):
    m = Point((a[0]+b[0])/2, (a[1]+b[1])/2)
    for k, v in ctx.items():
        if v.boundary.distance(m) < 0.6 and v.boundary.distance(Point(a)) < 0.6 and v.boundary.distance(Point(b)) < 0.6: return k
    for k, pts in SHORE.items():
        if LineString(pts).distance(m) < 0.8 and LineString(pts).distance(Point(a)) < 1.2 and LineString(pts).distance(Point(b)) < 1.2: return k
    return 'wall'
ks = [kind(edge[i], edge[(i+1) % len(edge)]) for i in range(len(edge))]
start = next(i for i in range(len(edge)) if ks[i] != ks[i-1])
runs = []
for j in range(len(edge)):
    i = (start + j) % len(edge)
    if not runs or runs[-1][0] != ks[i]: runs.append([ks[i], [edge[i]]])
    runs[-1][1].append(edge[(i+1) % len(edge)])
for k, pts in runs: print(k, len(pts), rnd(pts[0]), rnd(pts[-1]))
ends = {k: (pts[0], pts[-1]) for k, pts in runs if k.startswith('shore')}
top = {k: min(v, key=lambda p: p[1]) for k, v in ends.items()}
bot = {k: max(v, key=lambda p: p[1]) for k, v in ends.items()}
COAST = {   # from a shore's end round the headland to the next shore; past the data after the game map
    'coast-north': [top['shore-north'], (1454, 851), (1480, 851), (1501, 852), (1507, 846), (1516, 844), (1527, 835), (1533, 822),
                    (1534, 810), (1548, 799), (1548, 781), (1551, 768), (1566, 757), (1580, 749), (1588, 733), (1599, 718)],
    'coast-headland-north': [bot['shore-north'], (1448, 909), (1458, 908), (1476, 908), (1478, 918), (1484, 924), (1484, 950), (1483, 973),
                    (1474, 975), (1468, 980), (1448, 979), (1426, 980), top['shore-middle']],
    'coast-headland-south': [bot['shore-middle'], (1426, 1036), (1450, 1037), (1476, 1036), (1478, 1046), (1484, 1052), (1484, 1078), (1483, 1101),
                    (1474, 1103), (1468, 1108), (1448, 1107), (1426, 1108), top['shore-south']],
    'coast-south': [bot['shore-south'], (1426, 1196), (1450, 1197), (1476, 1196), (1478, 1206), (1484, 1213), (1484, 1236), (1489, 1250),
                    (1500, 1264), (1508, 1286), (1518, 1310), (1521, 1334), (1516, 1362), (1531, 1380), (1558, 1395), (1572, 1416)],
}
ISLET = [(1449, 1013), (1456, 1018), (1462, 1014), (1466, 1008), (1462, 1002), (1456, 999), (1451, 999), (1446, 1004)]

def d(pts, close=False):
    return 'M' + ' L'.join('%d,%d' % rnd(p) for p in pts) + (' Z' if close else '')
def dp(p): return ' '.join(d(list(r.coords)[:-1], True) for r in [p.exterior, *p.interiors])
G = {'jungle-paths': [], 'beaches': [], 'coast': [], 'exits': []}
G['jungle-paths'].append('<path id="floor-1" data-layer="floor-L0" class="rm-f-floor_field" fill-rule="evenodd" d="%s"/>' % dp(L0))
n = 0
def wall(g, i, pts, close=False):
    G[g].append('<path id="%s" data-layer="walls" class="rm-s-wall" d="%s"/>' % (i, d(pts, close)))
for k, pts in runs:
    if k == 'wall': n += 1; wall('jungle-paths', 'wall-%d' % n, pts)
    elif k.startswith('shore'): n += 1; wall('beaches', 'wall-%d' % n, pts); print(k, 'is wall-%d' % n)
for r in L0.interiors: n += 1; wall('jungle-paths', 'wall-%d' % n, list(r.coords)[:-1], True)
for k, pts in COAST.items(): n += 1; wall('coast', 'wall-%d' % n, pts); print(k, 'is wall-%d' % n)
n += 1; wall('coast', 'wall-%d' % n, ISLET, True); print('islet is wall-%d' % n)
for m, (k, p) in enumerate(ctx.items(), 2):
    print('floor-%d' % m, k)
    G['exits'].append('<path id="floor-%d" data-layer="context" class="rm-f-floor_field" data-covered="%s" d="%s"/>' % (m, EXIT[k][1], dp(p)))
names = {'jungle-paths': 'Jungle paths', 'beaches': 'Beaches', 'coast': 'Coast', 'exits': 'Exits'}
head = re.match(r'.*?</defs>\n', open('drawing.svg').read(), re.S).group(0)
open('out/drawing.svg', 'w').write(head + ''.join('<g id="%s" data-name="%s">\n%s\n</g>\n' % (g, names[g], '\n'.join(v)) for g, v in G.items()) + '</svg>\n')

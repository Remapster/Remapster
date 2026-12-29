"""Draw map 76/3: areas made of upright rectangles, joined by 8 px doorways."""
import re
from shapely.geometry import box, LineString, Point
from shapely.ops import unary_union, linemerge

CH = 29   # half a chamber
HALL = 61 # half a hall
W = 12    # half a corridor
D = 4     # half a doorway

def ch(cx, cy): return [box(cx-CH, cy-CH, cx+CH, cy+CH)]
def hall(cx, cy): return [box(cx-HALL, cy-HALL, cx+HALL, cy+HALL)]
def hbar(x0, x1, cy, w=W): return box(x0, cy-w, x1, cy+w)
def vbar(cx, y0, y1, w=W): return box(cx-w, y0, cx+w, y1)

def ell(cx, cy, dx, dy):
    """Corner corridor round (cx, cy): arms towards dx (east 1, west -1) and dy (south 1, north -1)."""
    xs = sorted((cx-dx*W, cx+dx*30)); ys = sorted((cy-dy*W, cy+dy*30))
    nx = sorted((cx+dx*30, cx+dx*35)); ny = sorted((cy+dy*30, cy+dy*35))
    return [box(xs[0], cy-W, xs[1], cy+W), box(cx-W, ys[0], cx+W, ys[1]),
            box(nx[0], cy-D, nx[1], cy+D), box(cx-D, ny[0], cx+D, ny[1])]

def straight_v(cx, y0, y1):
    return [vbar(cx, y0+5, y1-5), vbar(cx, y0, y0+5, D), vbar(cx, y1-5, y1, D)]
def straight_h(x0, x1, cy):
    return [hbar(x0+5, x1-5, cy), hbar(x0, x0+5, cy, D), hbar(x1-5, x1, cy, D)]

A = {}
def add(gid, name, rects): A[gid] = (name, unary_union(rects))

def both(gid, name, f):
    """The map is the same on both sides of x = 1024."""
    add('west-'+gid, 'West '+name, f(lambda x: x, 1))
    add('east-'+gid, 'East '+name, f(lambda x: 2048-x, -1))

def bar(m, x0, x1, cy, w=W):
    a, b = sorted((m(x0), m(x1))); return hbar(a, b, cy, w)

add('north-hall', 'North Hall', hall(1024, 896) + [hbar(931, 963, 896), hbar(1085, 1117, 896), vbar(1024, 957, 989)])
add('south-hall', 'South Hall', hall(1024, 1280) + [hbar(931, 963, 1280), hbar(1085, 1117, 1280), hbar(925, 931, 1280, D), hbar(1117, 1123, 1280, D), vbar(1024, 1187, 1219)])
add('centre-chamber', 'Centre Chamber', ch(1024, 1088))
add('north-stairway', 'North Stairway', straight_v(1024, 989, 1059))
add('south-stairway', 'South Stairway', straight_v(1024, 1117, 1187))
both('hall', 'Hall', lambda m, s: hall(m(832), 1024) + [vbar(m(832), 931, 963), bar(m, 893, 925, 1024),
    vbar(m(832), 925, 931, D), bar(m, 925, 931, 1024, D)])
both('north-chamber', 'North Chamber', lambda m, s: ch(m(832), 768))
both('north-corridor', 'North Corridor', lambda m, s: straight_h(*sorted((m(861), m(931))), 768))
both('north-end-chamber', 'North End Chamber', lambda m, s: ch(m(960), 768))
both('upper-corner', 'Upper Corner', lambda m, s: ell(m(832), 832, s, -1))
both('upper-chamber', 'Upper Chamber', lambda m, s: ch(m(896), 832))
both('north-hall-corner', 'North Hall Corner', lambda m, s: ell(m(896), 896, s, -1))
both('hall-end-chamber', 'Hall End Chamber', lambda m, s: ch(m(832), 896))
both('middle-chamber', 'Middle Chamber', lambda m, s: ch(m(960), 1024))
both('middle-corner', 'Middle Corner', lambda m, s: ell(m(960), 1088, s, -1))
both('south-end-chamber', 'South End Chamber', lambda m, s: ch(m(896), 1152))
both('lower-corner', 'Lower Corner', lambda m, s: ell(m(832), 1152, s, 1))
both('lower-chamber', 'Lower Chamber', lambda m, s: ch(m(832), 1216))
both('south-corner', 'South Corner', lambda m, s: ell(m(832), 1280, s, -1))
both('south-chamber', 'South Chamber', lambda m, s: ch(m(896), 1280))

traced = []
for i, d in re.findall(r'<path id="(wall-t\w+)"[^>]* d="([^"]+)"', open('walls.svg').read()):
    p = [tuple(map(float, q.split(','))) for q in re.findall(r'-?[\d.]+,-?[\d.]+', d)]
    if not d.strip().endswith('Z'): traced.append((i, LineString(p)))

def fmt(cs, close=False):
    cs = [(round(x), round(y)) for x, y in cs]
    if close: cs = cs[:-1]
    out = []
    for k, c in enumerate(cs):   # drop points in the middle of a straight run
        if close or 0 < k < len(cs)-1:
            a, b = cs[k-1], cs[(k+1) % len(cs)]
            if (c[0]-a[0])*(b[1]-c[1]) == (c[1]-a[1])*(b[0]-c[0]): continue
        out.append(c)
    return 'M' + ' L'.join(f'{x},{y}' for x, y in out) + (' Z' if close else '')

whole = unary_union([g for _, g in A.values()])
assert whole.geom_type == 'Polygon' and not whole.interiors, whole.geom_type
items = list(A.items())
for i, (a, (_, g)) in enumerate(items):
    assert g.geom_type in ('Polygon', 'MultiPolygon'), (a, g.geom_type)
    for b, (_, h) in items[i+1:]: assert g.intersection(h).area == 0, (a, b)

pieces = []
for gid, (_, g) in A.items():
    edge = g.boundary.intersection(whole.boundary)
    edge = linemerge([x for x in getattr(edge, 'geoms', [edge]) if x.length > 0]) if edge.geom_type != 'LineString' else edge
    pieces += [(gid, l) for l in getattr(edge, 'geoms', [edge])]
assert abs(sum(l.length for _, l in pieces) - whole.length) < 1e-6
# each traced id goes to the piece it runs along the most
best = {}
score = sorted(((t.intersection(l.buffer(3)).length, k, i) for i, t in traced for k, (_, l) in enumerate(pieces)), reverse=True)
used = set()
for s, k, i in score:
    if s > 6 and k not in best and i not in used: best[k] = i; used.add(i)
print('pieces', len(pieces), 'with traced id', len(best), 'traced unused', [i for i, _ in traced if i not in used])

n = f = 0; body = []
for gid, (name, g) in A.items():
    body.append(f'<g id="{gid}" data-name="{name}">')
    for k, p in enumerate(getattr(g, 'geoms', [g])):
        f += 1
        body.append(f'<path id="floor-{f}" class="rm-f-floor_built" data-layer="floor-L0" d="{fmt(p.exterior.coords, True)}"/>')
    for k, (q, l) in enumerate(pieces):
        if q != gid: continue
        n += 1
        body.append(f'<path id="{best.get(k, "wall-%d" % n)}" class="rm-s-wall_built" data-layer="walls" d="{fmt(l.coords)}"/>')
    body.append('</g>')
src = open('drawing.svg').read()
open('out/drawing.svg', 'w').write(src[:src.rindex('</svg>')] + '\n'.join(body) + '\n</svg>\n')
